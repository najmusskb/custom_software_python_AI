<script setup>
import { computed, onMounted, reactive, ref } from "vue";
import PosIcon from "@/components/PosIcon.vue";
import { createUser, deleteUser, fetchBranches, fetchUsers, updateUser } from "@/services/api";
import { useAppStore } from "@/stores/app";

const appStore = useAppStore();

const userTypes = [
  { value: "super_admin", label: "Super Admin" },
  { value: "admin", label: "Admin" },
  { value: "entry_user", label: "Entry User" },
  { value: "user", label: "User" },
];

const accessSections = [
  { key: "sales", label: "Sales" },
  { key: "purchase", label: "Purchase" },
  { key: "accounts", label: "Accounts" },
  { key: "hr", label: "HR & Payroll" },
  { key: "reports", label: "Reports" },
  { key: "administration", label: "Administration" },
];

const emptyForm = () => ({
  full_name: "",
  username: "",
  password: "",
  user_type: "entry_user",
  branch: "",
  email: "",
  mobile: "",
  designation: "",
  is_active: true,
  access_permissions: Object.fromEntries(accessSections.map((s) => [s.key, true])),
});

const form = reactive(emptyForm());
const users = ref([]);
const branches = ref([]);
const loading = ref(true);
const saving = ref(false);
const editingId = ref(null);
const error = ref("");
const accessOpen = ref(false);
const accessTarget = ref(null);
const toast = reactive({ show: false, key: 0, type: "success", title: "", message: "", time: "", ref: "" });
let toastTimer = null;

function showToast(type, title, message) {
  const now = new Date();
  toast.key += 1; toast.type = type; toast.title = title; toast.message = message;
  toast.time = now.toLocaleTimeString("en-GB", { hour12: false });
  toast.ref = String(now.getTime()).slice(-6);
  toast.show = true;
  if (toastTimer) clearTimeout(toastTimer);
  toastTimer = setTimeout(() => { toast.show = false; }, 3200);
}

const fields = [
  { key: "full_name", label: "Full Name", required: true, span: 2, placeholder: "Full name" },
  { key: "username", label: "User Name", required: true, placeholder: "username" },
  { key: "password", label: "Password", type: "password", placeholder: "Set password" },
  { key: "user_type", label: "User Type", type: "select" },
  { key: "branch", label: "Branch", type: "branch" },
  { key: "mobile", label: "Mobile", placeholder: "+880 1XXX-XXXXXX" },
  { key: "email", label: "Email", type: "email", placeholder: "user@company.com" },
  { key: "designation", label: "Designation", placeholder: "Manager / Cashier" },
];

const inputBase = "h-7 w-full rounded-[3px] border border-slate-400 bg-white px-2 text-[12px] text-slate-900 placeholder:text-slate-400 outline-none transition-colors focus:border-blue-700 focus:ring-1 focus:ring-blue-300";
const isEditing = computed(() => editingId.value !== null);
const isSuccess = computed(() => toast.type === "success");
const activeCount = computed(() => users.value.filter((u) => u.is_active).length);
const typeLabel = (v) => userTypes.find((t) => t.value === v)?.label || v || "-";
const isProtected = (row) => row?.user_type === "super_admin";
const branchLabel = (v) => branches.value.find((b) => String(b.id) === String(v))?.branch_name || "-";
const initials = computed(() => {
  const name = (form.full_name || "User").trim();
  return name.split(" ").filter(Boolean).slice(0, 2).map((p) => p[0]?.toUpperCase()).join("") || "US";
});

function normalizeAccess(perms) {
  const base = Object.fromEntries(accessSections.map((s) => [s.key, true]));
  if (perms && typeof perms === "object") {
    accessSections.forEach((s) => { if (typeof perms[s.key] === "boolean") base[s.key] = perms[s.key]; });
  }
  return base;
}

function resetForm() {
  Object.assign(form, emptyForm());
  editingId.value = null;
}

async function load() {
  loading.value = true; error.value = "";
  try {
    const [u, b] = await Promise.all([fetchUsers(), fetchBranches()]);
    users.value = u; branches.value = b;
  } catch (e) {
    error.value = "User/Branch data load korte parlam na. Migration run koro.";
  } finally {
    loading.value = false;
  }
}

function editRow(row) {
  if (isProtected(row)) return;
  editingId.value = row.id;
  Object.keys(emptyForm()).forEach((k) => { form[k] = row[k] ?? emptyForm()[k]; });
  form.branch = row.branch ?? "";
  form.password = "";
  form.access_permissions = normalizeAccess(row.access_permissions);
  window.scrollTo({ top: 0, behavior: "smooth" });
}

function openAccess(row) {
  if (isProtected(row)) return;
  accessTarget.value = row;
  form.access_permissions = normalizeAccess(row.access_permissions);
  accessOpen.value = true;
}

async function saveAccess() {
  if (!accessTarget.value) { accessOpen.value = false; return; }
  try {
    await updateUser(accessTarget.value.id, { access_permissions: { ...form.access_permissions } });
    showToast("success", "Access updated", `Permissions saved for ${accessTarget.value.username}.`);
    accessOpen.value = false;
    await load();
  } catch {
    showToast("error", "Update failed", "Could not save access permissions.");
  }
}

async function save() {
  if (!form.full_name.trim() || !form.username.trim() || (!isEditing.value && !form.password.trim())) {
    showToast("error", "Missing field", "Full name, username and password required.");
    return;
  }
  saving.value = true;
  try {
    const payload = { ...form, branch: form.branch || null, access_permissions: { ...form.access_permissions } };
    if (isEditing.value && !payload.password) delete payload.password;
    if (isEditing.value) {
      await updateUser(editingId.value, payload);
      showToast("success", "Updated successfully", "User info updated.");
    } else {
      await createUser(payload);
      showToast("success", "Saved successfully", "New user created.");
    }
    resetForm();
    await load();
  } catch (e) {
    const detail = e?.response?.data;
    const msg = detail?.username?.[0] || detail?.password?.[0] || (typeof detail === "string" ? detail : "Please check the submitted values.");
    showToast("error", "Save failed", msg);
  } finally {
    saving.value = false;
  }
}

async function removeRow(row) {
  if (isProtected(row)) return;
  if (!confirm(`Delete user "${row.username}"?`)) return;
  try {
    await deleteUser(row.id);
    if (editingId.value === row.id) resetForm();
    showToast("success", "Deleted", "User removed.");
    await load();
  } catch {
    showToast("error", "Delete failed", "Could not delete user.");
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
          <PosIcon name="hr" :size="17" />
        </span>
        <div class="min-w-0 leading-tight">
          <p class="truncate text-[14px] font-extrabold tracking-tight text-slate-900">Create User</p>
          <p class="truncate text-[10.5px] text-slate-400">Administration &middot; Create users and manage access</p>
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
          <span class="text-sm font-extrabold text-slate-400">{{ initials }}</span>
        </div>
        <div class="min-w-0">
          <p class="truncate text-[13px] font-extrabold text-slate-800">{{ form.full_name || "New User" }}</p>
          <p class="truncate text-[10.5px] text-slate-400">{{ form.username || "username" }} &middot; {{ typeLabel(form.user_type) }}</p>
        </div>
        <div class="ml-auto flex flex-wrap items-center gap-2">
          <label class="inline-flex items-center gap-2 text-[11px] font-semibold text-slate-700 cursor-pointer select-none">
            <input type="checkbox" v-model="form.is_active" class="h-3.5 w-3.5 rounded border-slate-300 text-blue-600 focus:ring-blue-400" />
            Active
          </label>
          <span v-if="isEditing" class="rounded-full bg-amber-50 px-2 py-0.5 text-[10px] font-bold text-amber-700 ring-1 ring-amber-200">Editing #{{ editingId }}</span>
        </div>
      </div>

      <div class="mt-3 grid grid-cols-1 gap-x-5 gap-y-1.5 md:grid-cols-2 xl:grid-cols-3">
        <div v-for="field in fields" :key="field.key" class="flex items-center gap-2" :class="field.span === 2 ? 'md:col-span-2 xl:col-span-3' : ''">
          <label :for="`usr-${field.key}`" class="w-[84px] shrink-0 text-right text-[10.5px] font-bold leading-tight text-blue-800">
            {{ field.label }} <span v-if="field.required || (field.key === 'password' && !isEditing)" class="text-rose-500">*</span>
          </label>
          <select v-if="field.type === 'select'" :id="`usr-${field.key}`" v-model="form[field.key]" :class="inputBase">
            <option v-for="opt in userTypes" :key="opt.value" :value="opt.value">{{ opt.label }}</option>
          </select>
          <select v-else-if="field.type === 'branch'" :id="`usr-${field.key}`" v-model="form[field.key]" :class="inputBase">
            <option value="">Select branch</option>
            <option v-for="b in branches" :key="b.id" :value="b.id">{{ b.branch_name }} ({{ b.branch_code }})</option>
          </select>
          <input v-else :id="`usr-${field.key}`" :type="field.type || 'text'" v-model="form[field.key]" :placeholder="field.key === 'password' && isEditing ? 'Leave blank to keep current' : field.placeholder" :class="inputBase" />
        </div>
      </div>

      <div class="mt-3 flex items-center justify-between border-t border-slate-100 pt-3">
        <p class="text-[10.5px] text-slate-400">User type controls role. Access button diye module permission set kora jabe.</p>
        <div class="flex items-center gap-2">
          <button v-if="isEditing" type="button" @click="resetForm" class="inline-flex h-8 items-center rounded-lg border border-slate-200 bg-white px-3 text-[11.5px] font-semibold text-slate-600 hover:bg-slate-50 cursor-pointer">Cancel</button>
          <button type="submit" :disabled="saving" class="inline-flex h-8 items-center gap-1.5 rounded-lg bg-gradient-to-r from-blue-500 to-indigo-600 px-4 text-[11.5px] font-bold text-white shadow-md shadow-indigo-500/30 transition-all hover:from-blue-600 hover:to-indigo-700 disabled:opacity-60 disabled:cursor-not-allowed cursor-pointer">
            <svg v-if="!saving" class="h-3.5 w-3.5" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><path d="M5 12l5 5L20 7"/></svg>
            {{ saving ? "Saving..." : (isEditing ? "Update User" : "Save User") }}
          </button>
        </div>
      </div>
    </form>

    <div class="rounded-xl border border-slate-200 bg-white shadow-sm overflow-hidden">
      <div class="flex items-center justify-between border-b border-slate-200 bg-slate-50/70 px-3 py-2">
        <div class="flex items-center gap-2">
          <p class="text-[12px] font-extrabold text-slate-800">User List</p>
          <span class="rounded bg-slate-200/70 px-1.5 py-0.5 text-[10px] font-bold text-slate-600">{{ users.length }}</span>
        </div>
        <button type="button" @click="load" class="inline-flex h-6 items-center gap-1 rounded border border-slate-300 bg-white px-2 text-[10px] font-semibold text-slate-600 hover:bg-slate-50 cursor-pointer">Refresh</button>
      </div>
      <div class="overflow-x-auto">
        <table class="min-w-full border-collapse border border-slate-300 text-left text-[11px]">
          <thead>
            <tr class="bg-slate-100 text-[10px] font-bold uppercase tracking-[0.02em] text-slate-700">
              <th class="w-9 border border-slate-300 px-1 py-0.5 text-center font-bold">#</th>
              <th class="border border-slate-300 px-2 py-0.5 font-bold">Full Name</th>
              <th class="border border-slate-300 px-2 py-0.5 font-bold">User Name</th>
              <th class="border border-slate-300 px-2 py-0.5 font-bold">Type</th>
              <th class="border border-slate-300 px-2 py-0.5 font-bold">Branch</th>
              <th class="border border-slate-300 px-2 py-0.5 font-bold">Mobile</th>
              <th class="border border-slate-300 px-2 py-0.5 font-bold">Status</th>
              <th class="border border-slate-300 px-2 py-0.5 font-bold text-right">Action</th>
            </tr>
          </thead>
          <tbody>
            <tr v-if="loading"><td colspan="8" class="border border-slate-300 px-2 py-4 text-center text-[11px] text-slate-400">Loading...</td></tr>
            <tr v-else-if="users.length === 0"><td colspan="8" class="border border-slate-300 px-2 py-4 text-center text-[11px] text-slate-400">No user found.</td></tr>
            <tr v-for="(row, i) in users" :key="row.id" class="transition-colors hover:bg-blue-50/60" :class="editingId === row.id ? 'bg-amber-50/70' : 'bg-white'">
              <td class="border border-slate-300 px-1 py-[2px] text-center text-slate-500">{{ i + 1 }}</td>
              <td class="border border-slate-300 px-2 py-[2px] font-semibold text-slate-900">{{ row.full_name }}</td>
              <td class="border border-slate-300 px-2 py-[2px] font-semibold text-slate-700 whitespace-nowrap">{{ row.username }}</td>
              <td class="border border-slate-300 px-2 py-[2px] text-slate-600 whitespace-nowrap">
                <span class="inline-flex items-center rounded px-1.5 py-[1px] text-[9px] font-bold leading-none"
                  :class="row.user_type === 'super_admin' || row.user_type === 'admin' ? 'bg-indigo-100 text-indigo-700' : row.user_type === 'entry_user' ? 'bg-sky-100 text-sky-700' : 'bg-slate-100 text-slate-600'">
                  {{ typeLabel(row.user_type) }}
                </span>
              </td>
              <td class="border border-slate-300 px-2 py-[2px] text-slate-600">{{ row.branch_name || '-' }}</td>
              <td class="border border-slate-300 px-2 py-[2px] text-slate-600 whitespace-nowrap">{{ row.mobile || '-' }}</td>
              <td class="border border-slate-300 px-2 py-[2px]">
                <span class="inline-flex items-center rounded px-1.5 py-[1px] text-[9px] font-bold leading-none" :class="row.is_active ? 'bg-emerald-100 text-emerald-700' : 'bg-slate-100 text-slate-500'">
                  {{ row.is_active ? "Active" : "Inactive" }}
                </span>
              </td>
              <td class="border border-slate-300 px-2 py-[2px]">
                <div class="flex items-center justify-end gap-1">
                  <template v-if="!isProtected(row)">
                    <button type="button" @click="openAccess(row)" title="Access" aria-label="Access"
                      class="inline-flex h-6 items-center gap-1 rounded border border-violet-200 bg-violet-50 px-1.5 text-[9px] font-bold text-violet-700 shadow-sm transition-colors hover:bg-violet-600 hover:border-violet-600 hover:text-white cursor-pointer">
                      <svg class="h-3 w-3" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="5" y="11" width="14" height="9" rx="2"/><path d="M8 11V8a4 4 0 1 1 8 0v3"/></svg>
                      Access
                    </button>
                    <button type="button" @click="editRow(row)" title="Edit" aria-label="Edit"
                      class="inline-flex h-6 w-6 items-center justify-center rounded border border-blue-200 bg-blue-50 text-blue-600 shadow-sm transition-colors hover:bg-blue-600 hover:border-blue-600 hover:text-white cursor-pointer">
                      <svg class="h-3 w-3" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M12 20h9"/><path d="M16.5 3.5a2.1 2.1 0 0 1 3 3L7 19l-4 1 1-4Z"/></svg>
                    </button>
                    <button type="button" @click="removeRow(row)" title="Delete" aria-label="Delete"
                      class="inline-flex h-6 w-6 items-center justify-center rounded border border-rose-200 bg-rose-50 text-rose-600 transition-colors hover:bg-rose-600 hover:text-white cursor-pointer">
                      <svg class="h-3 w-3" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M3 6h18"/><path d="M19 6l-1 14H6L5 6"/><path d="M9 6V4h6v2"/><path d="M10 11v5M14 11v5"/></svg>
                    </button>
                  </template>
                  <span v-else class="inline-flex items-center gap-1 rounded border border-indigo-200 bg-indigo-50 px-1.5 py-0.5 text-[9px] font-bold text-indigo-700">
                    <svg class="h-3 w-3" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><rect x="5" y="11" width="14" height="9" rx="2"/><path d="M8 11V8a4 4 0 1 1 8 0v3"/></svg>
                    Protected
                  </span>
                </div>
              </td>
            </tr>
          </tbody>
        </table>
      </div>
    </div>

    <div v-if="accessOpen" class="fixed inset-0 z-[200] flex items-center justify-center bg-slate-900/40 px-4" @click.self="accessOpen = false">
      <div class="w-full max-w-md rounded-xl border border-slate-200 bg-white shadow-2xl overflow-hidden">
        <div class="flex items-center justify-between border-b border-slate-200 bg-slate-50 px-4 py-2.5">
          <div>
            <p class="text-[13px] font-extrabold text-slate-900">User Access</p>
            <p class="text-[10px] text-slate-500">{{ accessTarget?.full_name }} ({{ accessTarget?.username }})</p>
          </div>
          <button type="button" @click="accessOpen = false" class="inline-flex h-7 w-7 items-center justify-center rounded-md text-slate-500 hover:bg-slate-200 cursor-pointer">
            <svg class="h-4 w-4" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M6 6l12 12M18 6 6 18"/></svg>
          </button>
        </div>
        <div class="p-4 grid grid-cols-2 gap-2">
          <label v-for="sec in accessSections" :key="sec.key" class="flex items-center gap-2 rounded-lg border border-slate-200 bg-slate-50/60 px-3 py-2 text-[11px] font-semibold text-slate-700 cursor-pointer hover:bg-white">
            <input type="checkbox" v-model="form.access_permissions[sec.key]" class="h-3.5 w-3.5 rounded border-slate-300 text-blue-600 focus:ring-blue-400" />
            {{ sec.label }}
          </label>
        </div>
        <div class="flex items-center justify-end gap-2 border-t border-slate-200 bg-slate-50 px-4 py-2.5">
          <button type="button" @click="accessOpen = false" class="inline-flex h-8 items-center rounded-lg border border-slate-200 bg-white px-3 text-[11.5px] font-semibold text-slate-600 hover:bg-slate-50 cursor-pointer">Cancel</button>
          <button type="button" @click="saveAccess" class="inline-flex h-8 items-center gap-1.5 rounded-lg bg-gradient-to-r from-blue-500 to-indigo-600 px-4 text-[11.5px] font-bold text-white shadow-md shadow-indigo-500/30 hover:from-blue-600 hover:to-indigo-700 cursor-pointer">Save Access</button>
        </div>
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
