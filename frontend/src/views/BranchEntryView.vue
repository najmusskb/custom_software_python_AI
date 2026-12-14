<script setup>
import { computed, onMounted, reactive, ref } from "vue";
import PosIcon from "@/components/PosIcon.vue";
import { createBranch, deleteBranch, fetchBranches, updateBranch } from "@/services/api";
import { useAppStore } from "@/stores/app";

const appStore = useAppStore();

const branchTypes = [
  { value: "main", label: "Main Branch" },
  { value: "sub", label: "Sub Branch" },
  { value: "warehouse", label: "Warehouse" },
  { value: "showroom", label: "Showroom" },
  { value: "other", label: "Other" },
];

const emptyForm = () => ({
  branch_name: "",
  branch_code: "",
  branch_type: "main",
  manager_name: "",
  phone: "",
  mobile: "",
  email: "",
  address_line1: "",
  address_line2: "",
  city: "",
  area: "",
  district: "",
  postal_code: "",
  country: "Bangladesh",
  opening_date: "",
  trade_license_no: "",
  bin_number: "",
  note: "",
  is_active: true,
});

const form = reactive(emptyForm());
const branches = ref([]);
const loading = ref(true);
const saving = ref(false);
const editingId = ref(null);
const error = ref("");
const logoFile = ref(null);
const logoPreview = ref("");
const existingLogo = ref("");
const toast = reactive({ show: false, key: 0, type: "success", title: "", message: "", time: "", ref: "" });
let toastTimer = null;

function showToast(type, title, message) {
  const now = new Date();
  toast.key += 1;
  toast.type = type;
  toast.title = title;
  toast.message = message;
  toast.time = now.toLocaleTimeString("en-GB", { hour12: false });
  toast.ref = String(now.getTime()).slice(-6);
  toast.show = true;
  if (toastTimer) clearTimeout(toastTimer);
  toastTimer = setTimeout(() => { toast.show = false; }, 3200);
}

const fields = [
  { key: "branch_name", label: "Branch Name", required: true, span: 2, placeholder: "Main Branch" },
  { key: "branch_code", label: "Branch Code", required: true, placeholder: "BR-001" },
  { key: "branch_type", label: "Branch Type", type: "select" },
  { key: "manager_name", label: "Manager", placeholder: "Manager name" },
  { key: "opening_date", label: "Opening Date", type: "date" },
  { key: "phone", label: "Phone", type: "tel", placeholder: "+880 1XXX-XXXXXX" },
  { key: "mobile", label: "Mobile", type: "tel", placeholder: "+880 1XXX-XXXXXX" },
  { key: "email", label: "Email", type: "email", placeholder: "branch@company.com" },
  { key: "address_line1", label: "Address 1", span: 2, placeholder: "House / Road / Block" },
  { key: "address_line2", label: "Address 2", placeholder: "Additional address" },
  { key: "area", label: "Area / Thana", placeholder: "Gulshan" },
  { key: "city", label: "City", placeholder: "Dhaka" },
  { key: "district", label: "District", placeholder: "Dhaka" },
  { key: "postal_code", label: "Postal Code", placeholder: "1212" },
  { key: "country", label: "Country", placeholder: "Bangladesh" },
  { key: "trade_license_no", label: "Trade License", placeholder: "TRAD-000000" },
  { key: "bin_number", label: "BIN Number", placeholder: "Business ID No." },
  { key: "note", label: "Note", type: "textarea", span: 2, placeholder: "Extra note about this branch..." },
];

const inputBase =
  "h-7 w-full rounded-[3px] border border-slate-400 bg-white px-2 text-[12px] text-slate-900 placeholder:text-slate-400 outline-none transition-colors focus:border-blue-700 focus:ring-1 focus:ring-blue-300";
const textareaBase =
  "w-full rounded-[3px] border border-slate-400 bg-white px-2 py-1 text-[12px] leading-snug text-slate-900 placeholder:text-slate-400 outline-none transition-colors focus:border-blue-700 focus:ring-1 focus:ring-blue-300 resize-y";

const isEditing = computed(() => editingId.value !== null);
const isSuccess = computed(() => toast.type === "success");
const activeCount = computed(() => branches.value.filter((b) => b.is_active).length);
const branchTypeLabel = (v) => branchTypes.find((t) => t.value === v)?.label || v || "-";
const initials = computed(() => {
  const name = (form.branch_name || "Branch").trim();
  return name.split(" ").filter(Boolean).slice(0, 2).map((p) => p[0]?.toUpperCase()).join("") || "BR";
});

function resetForm() {
  Object.assign(form, emptyForm());
  editingId.value = null;
  logoFile.value = null;
  logoPreview.value = "";
  existingLogo.value = "";
}

async function load() {
  loading.value = true;
  error.value = "";
  try {
    branches.value = await fetchBranches();
  } catch (e) {
    error.value = "Branch list load korte parlam na. Backend/migration check koro.";
  } finally {
    loading.value = false;
  }
}

function onLogoChange(event) {
  const file = event.target.files?.[0];
  if (!file) return;
  logoFile.value = file;
  logoPreview.value = URL.createObjectURL(file);
}

function cancelLogo(event) {
  logoFile.value = null;
  logoPreview.value = existingLogo.value;
  if (event?.target) event.target.value = "";
}

function editRow(row) {
  editingId.value = row.id;
  Object.keys(form).forEach((k) => { form[k] = row[k] ?? emptyForm()[k]; });
  form.opening_date = row.opening_date || "";
  existingLogo.value = row.logo_url || "";
  logoPreview.value = row.logo_url || "";
  logoFile.value = null;
  window.scrollTo({ top: 0, behavior: "smooth" });
}

async function save() {
  if (!form.branch_name.trim() || !form.branch_code.trim()) {
    showToast("error", "Missing field", "Branch name and code required.");
    return;
  }
  saving.value = true;
  try {
    const payload = new FormData();
    Object.entries(form).forEach(([key, value]) => {
      if (key === "opening_date") {
        if (value) payload.append(key, value);
        return;
      }
      if (key === "is_active") {
        payload.append(key, value ? "true" : "false");
        return;
      }
      payload.append(key, value ?? "");
    });
    if (logoFile.value) payload.append("logo", logoFile.value);

    if (isEditing.value) {
      await updateBranch(editingId.value, payload);
      showToast("success", "Updated successfully", "Branch info updated.");
    } else {
      await createBranch(payload);
      showToast("success", "Saved successfully", "New branch created.");
    }
    resetForm();
    await load();
  } catch (e) {
    const detail = e?.response?.data;
    const msg = detail?.branch_code?.[0] || (typeof detail === "string" ? detail : "Please check the submitted values.");
    showToast("error", "Save failed", msg);
  } finally {
    saving.value = false;
  }
}

async function removeRow(row) {
  if (!confirm(`Delete branch "${row.branch_name}"?`)) return;
  try {
    await deleteBranch(row.id);
    if (editingId.value === row.id) resetForm();
    showToast("success", "Deleted", "Branch removed.");
    await load();
  } catch {
    showToast("error", "Delete failed", "Could not delete branch.");
  }
}

const barcode = [1, 2, 1, 1, 3, 1, 2, 1, 1, 2, 3, 1, 1, 2, 1, 3, 1, 2, 2, 1, 3, 1, 2, 1, 1, 3, 1, 2];
onMounted(load);
</script>

<template>
  <div class="space-y-3">
    <div class="flex flex-col gap-2 rounded-xl border border-slate-200 bg-white/80 px-3.5 py-2 shadow-sm backdrop-blur sm:flex-row sm:items-center sm:justify-between">
      <div class="flex items-center gap-2.5 min-w-0">
        <span class="inline-flex h-9 w-9 shrink-0 items-center justify-center rounded-lg bg-gradient-to-br from-blue-500 to-indigo-600 text-white shadow-md shadow-indigo-500/30">
          <PosIcon name="administration" :size="17" />
        </span>
        <div class="min-w-0 leading-tight">
          <p class="truncate text-[14px] font-extrabold tracking-tight text-slate-900">Branch Entry</p>
          <p class="truncate text-[10.5px] text-slate-400">Administration &middot; Create and manage business branches</p>
        </div>
      </div>
      <div class="flex items-center gap-2 shrink-0">
        <span class="hidden items-center gap-1 rounded-full bg-emerald-50 px-2 py-0.5 text-[10px] font-bold text-emerald-700 ring-1 ring-emerald-200 sm:inline-flex">
          <span class="h-1.5 w-1.5 rounded-full bg-emerald-500 animate-pulse"></span> {{ activeCount }} Active
        </span>
        <button type="button" @click="resetForm" class="inline-flex h-8 items-center gap-1.5 rounded-lg border border-slate-200 bg-white px-3 text-[11.5px] font-semibold text-slate-700 transition-all hover:bg-slate-50 cursor-pointer">
          <svg class="h-3.5 w-3.5 text-slate-500" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M12 5v14M5 12h14"/></svg>
          New
        </button>
        <button type="button" @click="save" :disabled="saving" class="inline-flex h-8 items-center gap-1.5 rounded-lg bg-gradient-to-r from-blue-500 to-indigo-600 px-3.5 text-[11.5px] font-bold text-white shadow-md shadow-indigo-500/30 transition-all hover:from-blue-600 hover:to-indigo-700 disabled:opacity-60 disabled:cursor-not-allowed cursor-pointer">
          <svg v-if="!saving" class="h-3.5 w-3.5" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><path d="M5 12l5 5L20 7"/></svg>
          <svg v-else class="h-3.5 w-3.5 animate-spin" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 3a9 9 0 1 0 9 9" stroke-linecap="round"/></svg>
          {{ saving ? "Saving..." : (isEditing ? "Update" : "Save") }}
        </button>
      </div>
    </div>

    <div v-if="error" class="flex items-start gap-2 rounded-xl border border-rose-200 bg-rose-50 px-3.5 py-2 text-[11.5px] font-semibold text-rose-700">
      <svg class="mt-0.5 h-4 w-4 shrink-0" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><circle cx="12" cy="12" r="9"/><path d="M12 8v5M12 16h.01"/></svg>
      <span class="break-all">{{ error }}</span>
    </div>

    <form class="relative rounded-xl border border-slate-200 bg-white/85 p-4 shadow-sm backdrop-blur" @submit.prevent="save">
      <div class="pointer-events-none absolute inset-x-0 top-0 h-1 rounded-t-xl bg-blue-600"></div>

      <div class="flex flex-wrap items-center gap-3 border-b border-slate-100 pb-3">
        <div class="flex h-12 w-12 shrink-0 items-center justify-center overflow-hidden rounded-xl border border-slate-200 bg-gradient-to-br from-slate-50 to-slate-100 shadow-inner">
          <img v-if="logoPreview" :src="logoPreview" alt="Branch logo" class="h-full w-full object-contain" />
          <span v-else class="text-sm font-extrabold text-slate-400">{{ initials }}</span>
        </div>
        <div class="min-w-0">
          <p class="truncate text-[13px] font-extrabold text-slate-800">{{ form.branch_name || "New Branch" }}</p>
          <p class="truncate text-[10.5px] text-slate-400">{{ form.branch_code || "Branch code" }} &middot; {{ branchTypeLabel(form.branch_type) }}</p>
        </div>
        <div class="ml-auto flex flex-wrap items-center gap-2">
          <label class="inline-flex h-8 items-center gap-1.5 rounded-lg border border-slate-200 bg-white px-3 text-[11px] font-bold text-slate-700 transition-all hover:bg-slate-50 cursor-pointer">
            <svg class="h-3.5 w-3.5 text-slate-500" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M12 16V4m0 0 4 4m-4-4-4 4M4 16v3h16v-3"/></svg>
            {{ logoPreview ? "Change Logo" : "Upload Logo" }}
            <input type="file" accept="image/*" class="hidden" @change="onLogoChange" />
          </label>
          <button v-if="logoFile" type="button" @click="cancelLogo" class="inline-flex h-8 items-center rounded-lg px-2 text-[11px] font-semibold text-slate-500 hover:bg-slate-100 cursor-pointer">Cancel</button>
          <label class="inline-flex items-center gap-2 text-[11px] font-semibold text-slate-700 cursor-pointer select-none ml-1">
            <input type="checkbox" v-model="form.is_active" class="h-3.5 w-3.5 rounded border-slate-300 text-blue-600 focus:ring-blue-400" />
            Active
          </label>
          <span v-if="isEditing" class="rounded-full bg-amber-50 px-2 py-0.5 text-[10px] font-bold text-amber-700 ring-1 ring-amber-200">Editing #{{ editingId }}</span>
        </div>
      </div>

      <div class="mt-3 grid grid-cols-1 gap-x-5 gap-y-1.5 md:grid-cols-2 xl:grid-cols-3">
        <div v-for="field in fields" :key="field.key" class="flex items-center gap-2" :class="field.span === 2 ? 'md:col-span-2 xl:col-span-3' : ''">
          <label :for="`br-${field.key}`" class="w-[84px] shrink-0 text-right text-[10.5px] font-bold leading-tight text-blue-800">
            {{ field.label }} <span v-if="field.required" class="text-rose-500">*</span>
          </label>
          <textarea v-if="field.type === 'textarea'" :id="`br-${field.key}`" v-model="form[field.key]" rows="2" :placeholder="field.placeholder" :class="textareaBase"></textarea>
          <select v-else-if="field.type === 'select'" :id="`br-${field.key}`" v-model="form[field.key]" :class="inputBase">
            <option v-for="opt in branchTypes" :key="opt.value" :value="opt.value">{{ opt.label }}</option>
          </select>
          <input v-else :id="`br-${field.key}`" :type="field.type || 'text'" v-model="form[field.key]" :placeholder="field.placeholder" :class="inputBase" />
        </div>
      </div>

      <div class="mt-3 flex items-center justify-between border-t border-slate-100 pt-3">
        <p class="text-[10.5px] text-slate-400">Branch info reports, invoice header, and user assignment e use hobe.</p>
        <div class="flex items-center gap-2">
          <button v-if="isEditing" type="button" @click="resetForm" class="inline-flex h-8 items-center rounded-lg border border-slate-200 bg-white px-3 text-[11.5px] font-semibold text-slate-600 hover:bg-slate-50 cursor-pointer">Cancel</button>
          <button type="submit" :disabled="saving" class="inline-flex h-8 items-center gap-1.5 rounded-lg bg-gradient-to-r from-blue-500 to-indigo-600 px-4 text-[11.5px] font-bold text-white shadow-md shadow-indigo-500/30 transition-all hover:from-blue-600 hover:to-indigo-700 disabled:opacity-60 disabled:cursor-not-allowed cursor-pointer">
            <svg v-if="!saving" class="h-3.5 w-3.5" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><path d="M5 12l5 5L20 7"/></svg>
            {{ saving ? "Saving..." : (isEditing ? "Update Branch" : "Save Branch") }}
          </button>
        </div>
      </div>
    </form>

    <div class="rounded-xl border border-slate-200 bg-white shadow-sm overflow-hidden">
      <div class="flex items-center justify-between border-b border-slate-200 bg-slate-50/70 px-3 py-2">
        <div class="flex items-center gap-2">
          <p class="text-[12px] font-extrabold text-slate-800">Branch List</p>
          <span class="rounded bg-slate-200/70 px-1.5 py-0.5 text-[10px] font-bold text-slate-600">{{ branches.length }}</span>
        </div>
        <button type="button" @click="load" class="inline-flex h-6 items-center gap-1 rounded border border-slate-300 bg-white px-2 text-[10px] font-semibold text-slate-600 hover:bg-slate-50 cursor-pointer">Refresh</button>
      </div>
      <div class="overflow-x-auto">
        <table class="min-w-full border-collapse border border-slate-300 text-left text-[11px]">
          <thead>
            <tr class="bg-slate-100 text-[10px] font-bold uppercase tracking-[0.02em] text-slate-700">
              <th class="w-9 border border-slate-300 px-1 py-0.5 text-center font-bold">Logo</th>
              <th class="border border-slate-300 px-2 py-0.5 font-bold">Code</th>
              <th class="border border-slate-300 px-2 py-0.5 font-bold">Branch Name</th>
              <th class="border border-slate-300 px-2 py-0.5 font-bold">Type</th>
              <th class="border border-slate-300 px-2 py-0.5 font-bold">Manager</th>
              <th class="border border-slate-300 px-2 py-0.5 font-bold">Phone</th>
              <th class="border border-slate-300 px-2 py-0.5 font-bold">City</th>
              <th class="border border-slate-300 px-2 py-0.5 font-bold">Status</th>
              <th class="border border-slate-300 px-2 py-0.5 font-bold text-right">Action</th>
            </tr>
          </thead>
          <tbody>
            <tr v-if="loading"><td colspan="9" class="border border-slate-300 px-2 py-4 text-center text-[11px] text-slate-400">Loading...</td></tr>
            <tr v-else-if="branches.length === 0"><td colspan="9" class="border border-slate-300 px-2 py-4 text-center text-[11px] text-slate-400">No branch found.</td></tr>
            <tr v-for="row in branches" :key="row.id" class="transition-colors hover:bg-blue-50/60" :class="editingId === row.id ? 'bg-amber-50/70' : 'bg-white'">
              <td class="border border-slate-300 px-1 py-[2px] text-center">
                <div class="mx-auto flex h-6 w-6 items-center justify-center overflow-hidden rounded border border-slate-200 bg-slate-50">
                  <img v-if="row.logo_url" :src="row.logo_url" alt="logo" class="h-full w-full object-contain" />
                  <span v-else class="text-[7px] font-extrabold text-slate-400">{{ (row.branch_name || 'B').slice(0,2).toUpperCase() }}</span>
                </div>
              </td>
              <td class="border border-slate-300 px-2 py-[2px] font-semibold text-slate-700 whitespace-nowrap">{{ row.branch_code }}</td>
              <td class="border border-slate-300 px-2 py-[2px] font-semibold text-slate-900">{{ row.branch_name }}</td>
              <td class="border border-slate-300 px-2 py-[2px] text-slate-600 whitespace-nowrap">{{ branchTypeLabel(row.branch_type) }}</td>
              <td class="border border-slate-300 px-2 py-[2px] text-slate-600">{{ row.manager_name || "-" }}</td>
              <td class="border border-slate-300 px-2 py-[2px] text-slate-600 whitespace-nowrap">{{ row.mobile || row.phone || "-" }}</td>
              <td class="border border-slate-300 px-2 py-[2px] text-slate-600">{{ row.city || "-" }}</td>
              <td class="border border-slate-300 px-2 py-[2px]">
                <span class="inline-flex items-center rounded px-1.5 py-[1px] text-[9px] font-bold leading-none" :class="row.is_active ? 'bg-emerald-100 text-emerald-700' : 'bg-slate-100 text-slate-500'">
                  {{ row.is_active ? "Active" : "Inactive" }}
                </span>
              </td>
              <td class="border border-slate-300 px-2 py-[2px]">
                <div class="flex items-center justify-end gap-1">
                  <button type="button" @click="editRow(row)" title="Edit" aria-label="Edit"
                    class="inline-flex h-6 w-6 items-center justify-center rounded border border-blue-200 bg-blue-50 text-blue-600 shadow-sm transition-colors hover:bg-blue-600 hover:border-blue-600 hover:text-white cursor-pointer">
                    <svg class="h-3 w-3" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
                      <path d="M12 20h9"/><path d="M16.5 3.5a2.1 2.1 0 0 1 3 3L7 19l-4 1 1-4Z"/>
                    </svg>
                  </button>
                  <button type="button" @click="removeRow(row)" title="Delete" aria-label="Delete"
                    class="inline-flex h-6 w-6 items-center justify-center rounded border border-rose-200 bg-rose-50 text-rose-600 transition-colors hover:bg-rose-600 hover:text-white cursor-pointer">
                    <svg class="h-3 w-3" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
                      <path d="M3 6h18"/><path d="M19 6l-1 14H6L5 6"/><path d="M9 6V4h6v2"/><path d="M10 11v5M14 11v5"/>
                    </svg>
                  </button>
                </div>
              </td>
            </tr>
          </tbody>
        </table>
      </div>
    </div>

    <Teleport to="body">
      <div class="pointer-events-none fixed inset-x-0 top-3 z-[999] flex justify-center px-4">
        <Transition name="receipt">
          <div v-if="toast.show" :key="toast.key" class="pointer-events-auto w-[304px] max-w-[92vw]">
            <div class="relative z-10 -mb-px mx-auto flex h-3.5 w-44 items-center justify-between rounded-[4px] rounded-b-none bg-gradient-to-b from-slate-700 to-slate-950 px-2 shadow-[0_3px_10px_rgba(2,6,23,0.55)] ring-1 ring-black/50">
              <span class="h-1 w-1 rounded-full bg-emerald-400 shadow-[0_0_7px_#34d399]"></span>
              <span class="max-w-[96px] truncate text-[6px] font-black uppercase tracking-[0.32em] text-white/30">{{ appStore.displayName }}</span>
              <span class="h-1 w-1 rounded-full bg-white/15"></span>
            </div>
            <div class="receipt-shadow">
              <div class="receipt-paper receipt-mask bg-white px-4 pb-6 pt-3 text-slate-800">
                <img v-if="appStore.logoUrl" :src="appStore.logoUrl" alt="logo" class="mx-auto mb-1 h-6 w-auto max-w-[110px] object-contain" />
                <p class="truncate text-center text-[7.5px] font-black uppercase tracking-[0.34em] text-slate-400">{{ appStore.displayName }} &middot; System</p>
                <div class="mt-2 flex items-center justify-center gap-1.5">
                  <span class="flex h-5 w-5 shrink-0 items-center justify-center rounded-full text-white" :class="isSuccess ? 'bg-emerald-500' : 'bg-rose-500'">
                    <svg v-if="isSuccess" class="h-3 w-3" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3"><path d="M5 12.5l4.5 4.5L19 7.5" stroke-linecap="round" stroke-linejoin="round"/></svg>
                    <svg v-else class="h-3 w-3" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6"><path d="M12 8v5M12 16.5h.01" stroke-linecap="round"/></svg>
                  </span>
                  <p class="text-[14px] font-extrabold tracking-tight text-slate-900">{{ toast.title }}</p>
                </div>
                <p class="mt-0.5 text-center text-[10px] leading-snug text-slate-500">{{ toast.message }}</p>
                <div class="my-2.5 border-t border-dashed border-slate-300"></div>
                <div class="space-y-1 font-mono text-[9px] uppercase tracking-[0.12em]">
                  <div class="flex items-center justify-between"><span class="text-slate-400">Status</span><span class="font-bold" :class="isSuccess ? 'text-emerald-600' : 'text-rose-600'">{{ isSuccess ? "Confirmed" : "Failed" }}</span></div>
                  <div class="flex items-center justify-between"><span class="text-slate-400">Time</span><span class="font-bold text-slate-700">{{ toast.time }}</span></div>
                  <div class="flex items-center justify-between"><span class="text-slate-400">Ref</span><span class="font-bold text-slate-700">#{{ toast.ref }}</span></div>
                </div>
                <div class="mt-2.5 flex h-6 items-stretch justify-center gap-[1.5px]">
                  <span v-for="(bar, index) in barcode" :key="index" class="bg-slate-800" :style="{ width: bar + 'px' }"></span>
                </div>
                <p class="mt-1.5 text-center font-mono text-[7.5px] uppercase tracking-[0.28em] text-slate-400">Thank you</p>
              </div>
            </div>
          </div>
        </Transition>
      </div>
    </Teleport>
  </div>
</template>

<style scoped>
.receipt-shadow { filter: drop-shadow(0 16px 24px rgba(2, 6, 23, 0.28)); }
.receipt-mask {
  --r: 8px;
  -webkit-mask: linear-gradient(#000 0 0) top / 100% calc(100% - var(--r)) no-repeat, conic-gradient(from -45deg at bottom, #0000, #000 1deg 89deg, #0000 90deg) bottom / calc(2 * var(--r)) var(--r) repeat-x;
  mask: linear-gradient(#000 0 0) top / 100% calc(100% - var(--r)) no-repeat, conic-gradient(from -45deg at bottom, #0000, #000 1deg 89deg, #0000 90deg) bottom / calc(2 * var(--r)) var(--r) repeat-x;
}
.receipt-paper { clip-path: inset(0 0 100% 0); animation: printOut 0.85s cubic-bezier(0.22, 0.9, 0.3, 1) forwards; }
.receipt-enter-active { transition: opacity 0.25s ease, transform 0.5s cubic-bezier(0.34, 1.4, 0.64, 1); }
.receipt-enter-from { opacity: 0; transform: translateY(-10px) scale(0.97); }
.receipt-leave-active { transition: opacity 0.3s ease, transform 0.35s ease; }
.receipt-leave-to { opacity: 0; transform: translateY(-8px) scale(0.98); }
@keyframes printOut { from { clip-path: inset(0 0 100% 0); } to { clip-path: inset(0 0 0 0); } }
</style>
