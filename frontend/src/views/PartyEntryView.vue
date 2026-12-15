<script setup>
import { computed, onBeforeUnmount, onMounted, reactive, ref, watch } from "vue";
import { useRoute } from "vue-router";
import PosIcon from "@/components/PosIcon.vue";
import {
  createParty,
  deleteParty,
  fetchNameEntries,
  fetchParties,
  fetchPartyNextCode,
  updateParty,
} from "@/services/api";
import { useAppStore } from "@/stores/app";

const route = useRoute();
const appStore = useAppStore();

const partyConfig = {
  suppliers: {
    title: "Supplier Entry",
    singular: "Supplier",
    codeField: "supplier_code",
    nameField: "supplier_name",
  },
  customers: {
    title: "Customer Entry",
    singular: "Customer",
    codeField: "customer_code",
    nameField: "customer_name",
  },
};

const config = computed(() => partyConfig[route.meta.resource] || partyConfig.suppliers);
const branchId = computed(() => appStore.currentBranchId);
const currentBranch = computed(
  () =>
    appStore.branches.find(
      (b) => String(b.id) === String(appStore.currentBranchId ?? "")
    ) || null
);

const emptyForm = () => ({
  [config.value.codeField]: "",
  [config.value.nameField]: "",
  owner_name: "",
  address: "",
  area: "",
  phone: "",
  mobile: "",
  contact_person: "",
  email: "",
  previous_due: "0",
  is_active: true,
});

const form = reactive(emptyForm());
const rows = ref([]);
const areas = ref([]);
const areaSearch = ref("");
const areaOpen = ref(false);
const areaHighlight = ref(0);
const areaWrapper = ref(null);
const areaInput = ref(null);
const editingId = ref(null);
const loading = ref(false);
const saving = ref(false);
const error = ref("");
const toast = reactive({ show: false, type: "success", title: "", message: "" });
let toastTimer = null;

const isEditing = computed(() => editingId.value !== null);
const activeCount = computed(() => rows.value.filter((row) => row.is_active).length);
const initials = computed(() => {
  const name = (form[config.value.nameField] || config.value.singular).trim();
  return name
    .split(/\s+/)
    .filter(Boolean)
    .slice(0, 2)
    .map((part) => part[0]?.toUpperCase())
    .join("") || config.value.singular.slice(0, 2).toUpperCase();
});
const selectedAreaName = computed(() => {
  const selected = areas.value.find((area) => String(area.id) === String(form.area));
  return selected?.area_name || "";
});
const filteredAreas = computed(() => {
  const query = areaSearch.value.trim().toLowerCase();
  if (!query) return areas.value;
  return areas.value.filter((area) =>
    String(area.area_name || "").toLowerCase().includes(query)
  );
});

function showToast(type, title, message) {
  toast.type = type;
  toast.title = title;
  toast.message = message;
  toast.show = true;
  if (toastTimer) clearTimeout(toastTimer);
  toastTimer = setTimeout(() => { toast.show = false; }, 2800);
}

function syncAreaSearch() {
  areaSearch.value = selectedAreaName.value;
  areaHighlight.value = 0;
}

function openAreaSelect() {
  areaOpen.value = true;
  const selectedIndex = filteredAreas.value.findIndex(
    (area) => String(area.id) === String(form.area)
  );
  areaHighlight.value = selectedIndex >= 0 ? selectedIndex : 0;
}

function closeAreaSelect() {
  areaOpen.value = false;
  syncAreaSearch();
}

function toggleAreaSelect() {
  if (areaOpen.value) {
    closeAreaSelect();
  } else {
    openAreaSelect();
    areaInput.value?.focus();
  }
}

function selectArea(area) {
  form.area = area.id;
  areaSearch.value = area.area_name || "";
  areaOpen.value = false;
}

function clearAreaSearch() {
  form.area = "";
  areaSearch.value = "";
  areaHighlight.value = 0;
  areaOpen.value = true;
  areaInput.value?.focus();
}

function handleAreaInput() {
  areaOpen.value = true;
  areaHighlight.value = 0;
}

function handleAreaKeydown(event) {
  if (event.key === "ArrowDown") {
    event.preventDefault();
    if (!areaOpen.value) {
      openAreaSelect();
      return;
    }
    if (filteredAreas.value.length) {
      areaHighlight.value = (areaHighlight.value + 1) % filteredAreas.value.length;
    }
  } else if (event.key === "ArrowUp") {
    event.preventDefault();
    if (!areaOpen.value) {
      openAreaSelect();
      return;
    }
    if (filteredAreas.value.length) {
      areaHighlight.value =
        (areaHighlight.value - 1 + filteredAreas.value.length) % filteredAreas.value.length;
    }
  } else if (event.key === "Enter") {
    if (areaOpen.value) {
      event.preventDefault();
      const area = filteredAreas.value[areaHighlight.value];
      if (area) selectArea(area);
    }
  } else if (event.key === "Escape") {
    if (areaOpen.value) {
      event.preventDefault();
      closeAreaSelect();
    }
  } else if (event.key === "Tab" && areaOpen.value) {
    closeAreaSelect();
  }
}

function handleAreaDocumentMousedown(event) {
  if (areaOpen.value && areaWrapper.value && !areaWrapper.value.contains(event.target)) {
    closeAreaSelect();
  }
}

async function resetForm(fetchCode = true) {
  Object.assign(form, emptyForm());
  closeAreaSelect();
  editingId.value = null;
  error.value = "";
  if (fetchCode && branchId.value) {
    try {
      form[config.value.codeField] = await fetchPartyNextCode(route.meta.resource, branchId.value);
    } catch {
      form[config.value.codeField] = "";
    }
  }
}

async function load() {
  if (!branchId.value) {
    rows.value = [];
    areas.value = [];
    error.value = "No active branch selected.";
    return;
  }
  loading.value = true;
  error.value = "";
  try {
    const [partyRows, areaRows] = await Promise.all([
      fetchParties(route.meta.resource, branchId.value),
      fetchNameEntries("areas", branchId.value),
    ]);
    rows.value = Array.isArray(partyRows) ? partyRows : [];
    areas.value = Array.isArray(areaRows) ? areaRows : [];
  } catch (e) {
    rows.value = [];
    areas.value = [];
    error.value = e?.response?.data?.detail || "Could not load party data.";
  } finally {
    loading.value = false;
  }
}

async function save() {
  const code = form[config.value.codeField].trim();
  const name = form[config.value.nameField].trim();
  if (!branchId.value) {
    showToast("error", "Validation", "No active branch selected.");
    return;
  }
  if (!code || !name) {
    showToast("error", "Validation", `${config.value.singular} code and name are required.`);
    return;
  }
  saving.value = true;
  try {
    const payload = {
      ...form,
      branch: branchId.value,
      area: form.area || null,
      previous_due: form.previous_due === "" ? "0" : form.previous_due,
    };
    if (isEditing.value) {
      await updateParty(route.meta.resource, editingId.value, payload);
    } else {
      await createParty(route.meta.resource, payload);
    }
    showToast(
      "success",
      isEditing.value ? "Updated" : "Saved",
      `${name} ${isEditing.value ? "updated" : "added"} successfully.`
    );
    await resetForm();
    await load();
  } catch (e) {
    const data = e?.response?.data;
    let message = data?.detail || "Could not save entry.";
    if (data && typeof data === "object") {
      const firstKey = Object.keys(data)[0];
      if (firstKey) {
        const value = data[firstKey];
        message = Array.isArray(value) ? value[0] : value;
      }
    }
    showToast("error", "Save failed", message);
  } finally {
    saving.value = false;
  }
}

function editRow(row) {
  editingId.value = row.id;
  Object.keys(emptyForm()).forEach((key) => {
    form[key] = row[key] ?? emptyForm()[key];
  });
  form.area = row.area ?? "";
  form.previous_due = String(row.previous_due ?? "0");
  window.scrollTo({ top: 0, behavior: "smooth" });
}

async function removeRow(row) {
  const name = row[config.value.nameField];
  if (!window.confirm(`Delete "${name}"?`)) return;
  try {
    await deleteParty(route.meta.resource, row.id);
    if (editingId.value === row.id) await resetForm();
    showToast("success", "Deleted", `${name} removed.`);
    await load();
  } catch (e) {
    showToast("error", "Delete failed", e?.response?.data?.detail || "Could not delete entry.");
  }
}

watch([areas, () => form.area], () => {
  if (!areaOpen.value) syncAreaSearch();
});

watch([() => route.meta.resource, branchId], async () => {
  await resetForm();
  await load();
});

onMounted(async () => {
  document.addEventListener("mousedown", handleAreaDocumentMousedown);
  if (!appStore.branches.length) await appStore.loadBranches();
  await resetForm();
  await load();
});

onBeforeUnmount(() => {
  document.removeEventListener("mousedown", handleAreaDocumentMousedown);
  if (toastTimer) clearTimeout(toastTimer);
});
</script>

<template>
  <div class="space-y-3">
    <div class="flex flex-col gap-2 rounded-xl border border-slate-200 bg-white/80 px-3.5 py-2 shadow-sm backdrop-blur sm:flex-row sm:items-center sm:justify-between">
      <div class="flex items-center gap-2.5 min-w-0">
        <span class="inline-flex h-9 w-9 shrink-0 items-center justify-center rounded-lg bg-gradient-to-br from-blue-500 to-indigo-600 text-white shadow-md shadow-indigo-500/30">
          <PosIcon name="hr" :size="17" />
        </span>
        <div class="min-w-0 leading-tight">
          <p class="truncate text-[14px] font-extrabold tracking-tight text-slate-900">{{ config.title }}</p>
          <p class="truncate text-[10.5px] text-slate-400">Administration &middot; Branch-wise {{ config.singular.toLowerCase() }} setup</p>
        </div>
      </div>
      <div class="flex items-center gap-2">
        <span class="inline-flex h-7 max-w-[240px] items-center gap-1.5 truncate rounded-full bg-slate-100 px-2.5 text-[10px] font-bold text-slate-600 ring-1 ring-slate-200">
          <span class="h-1.5 w-1.5 shrink-0 rounded-full bg-emerald-500 animate-pulse"></span>
          <span class="truncate">{{ currentBranch?.branch_name || "No active branch" }}</span>
        </span>
        <button type="button" @click="resetForm()" class="inline-flex h-8 items-center gap-1 rounded-lg border border-slate-200 bg-white px-3 text-[11.5px] font-semibold text-slate-700 hover:bg-slate-50 cursor-pointer">
          <svg class="h-3.5 w-3.5" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M12 5v14M5 12h14"/></svg>
          New
        </button>
        <button type="button" @click="save" :disabled="saving" class="inline-flex h-8 items-center gap-1.5 rounded-lg bg-gradient-to-r from-blue-500 to-indigo-600 px-3.5 text-[11.5px] font-bold text-white shadow-md shadow-indigo-500/30 disabled:opacity-60 cursor-pointer">
          {{ saving ? "Saving..." : (isEditing ? "Update" : "Save") }}
        </button>
      </div>
    </div>

    <div v-if="error" class="flex items-start gap-2 rounded-xl border border-rose-200 bg-rose-50 px-3.5 py-2 text-[11.5px] font-semibold text-rose-700">
      <svg class="mt-0.5 h-4 w-4 shrink-0" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><circle cx="12" cy="12" r="9"/><path d="M12 8v5M12 16h.01"/></svg>
      <span>{{ error }}</span>
    </div>

    <form class="relative rounded-xl border border-slate-200 bg-white/85 p-4 shadow-sm backdrop-blur" @submit.prevent="save">
      <div class="pointer-events-none absolute inset-x-0 top-0 h-1 rounded-t-xl bg-blue-600"></div>
      <div class="flex flex-wrap items-center gap-3 border-b border-slate-100 pb-3">
        <div class="flex h-12 w-12 shrink-0 items-center justify-center rounded-xl border border-slate-200 bg-gradient-to-br from-slate-50 to-slate-100 shadow-inner">
          <span class="text-sm font-extrabold text-slate-400">{{ initials }}</span>
        </div>
        <div class="min-w-0">
          <p class="truncate text-[13px] font-extrabold text-slate-800">{{ form[config.nameField] || `New ${config.singular}` }}</p>
          <p class="truncate text-[10.5px] text-slate-400">{{ form[config.codeField] || "Generating code..." }} &middot; {{ config.singular }}</p>
        </div>
        <div class="ml-auto flex items-center gap-2">
          <label class="inline-flex items-center gap-2 text-[11px] font-semibold text-slate-700 cursor-pointer">
            <input type="checkbox" v-model="form.is_active" class="h-3.5 w-3.5 rounded border-slate-300 text-blue-600 focus:ring-blue-400" />
            Active
          </label>
          <span v-if="isEditing" class="rounded-full bg-amber-50 px-2 py-0.5 text-[10px] font-bold text-amber-700 ring-1 ring-amber-200">Editing #{{ editingId }}</span>
        </div>
      </div>

      <div class="mt-3 grid grid-cols-1 gap-x-5 gap-y-2 md:grid-cols-2 xl:grid-cols-3">
        <div class="flex items-center gap-2">
          <label class="w-[92px] shrink-0 text-right text-[10.5px] font-bold text-blue-800">{{ config.singular }} Code <span class="text-rose-500">*</span></label>
          <input v-model="form[config.codeField]" type="text" readonly class="h-7 w-full rounded-[3px] border border-slate-300 bg-slate-100 px-2 text-[12px] font-bold text-slate-700" />
        </div>
        <div class="flex items-center gap-2 md:col-span-1 xl:col-span-2">
          <label class="w-[92px] shrink-0 text-right text-[10.5px] font-bold text-blue-800">{{ config.singular }} Name <span class="text-rose-500">*</span></label>
          <input v-model="form[config.nameField]" type="text" placeholder="Enter name" class="h-7 w-full rounded-[3px] border border-slate-400 bg-white px-2 text-[12px] outline-none focus:border-blue-700 focus:ring-1 focus:ring-blue-300" />
        </div>
        <div class="flex items-center gap-2">
          <label class="w-[92px] shrink-0 text-right text-[10.5px] font-bold text-blue-800">Owner Name</label>
          <input v-model="form.owner_name" type="text" placeholder="Owner name" class="h-7 w-full rounded-[3px] border border-slate-400 bg-white px-2 text-[12px] outline-none focus:border-blue-700" />
        </div>
        <div class="flex items-center gap-2">
          <label class="w-[92px] shrink-0 text-right text-[10.5px] font-bold text-blue-800">Address</label>
          <input v-model="form.address" type="text" placeholder="Address" class="h-7 w-full rounded-[3px] border border-slate-400 bg-white px-2 text-[12px] outline-none focus:border-blue-700" />
        </div>
        <div class="flex items-center gap-2">
          <label class="w-[92px] shrink-0 text-right text-[10.5px] font-bold text-blue-800">Select Area</label>
          <div ref="areaWrapper" class="relative flex-1">
            <input
              ref="areaInput"
              v-model="areaSearch"
              type="text"
              placeholder="Search area"
              autocomplete="off"
              role="combobox"
              aria-autocomplete="list"
              aria-controls="area-options"
              :aria-expanded="areaOpen"
              class="h-7 w-full rounded-[3px] border border-slate-400 bg-white px-2 pr-11 text-[12px] outline-none focus:border-blue-700"
              @focus="openAreaSelect"
              @click="openAreaSelect"
              @input="handleAreaInput"
              @keydown="handleAreaKeydown"
            />
            <button
              v-if="areaSearch || form.area"
              type="button"
              tabindex="-1"
              title="Clear area"
              class="absolute right-6 top-1/2 flex h-5 w-5 -translate-y-1/2 items-center justify-center rounded text-slate-400 hover:bg-slate-100 hover:text-slate-600 cursor-pointer"
              @mousedown.prevent="clearAreaSearch"
            >
              <svg class="h-3 w-3" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M18 6 6 18M6 6l12 12"/></svg>
            </button>
            <button
              type="button"
              tabindex="-1"
              class="absolute right-1 top-1/2 flex h-5 w-5 -translate-y-1/2 items-center justify-center rounded text-slate-500 hover:bg-slate-100 cursor-pointer"
              @click="toggleAreaSelect"
            >
              <svg class="h-3 w-3 transition-transform" :class="areaOpen ? 'rotate-180' : ''" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="m6 9 6 6 6-6"/></svg>
            </button>
            <div v-if="areaOpen" id="area-options" role="listbox" class="absolute left-0 right-0 top-full z-30 mt-1 max-h-52 overflow-auto rounded-[3px] border border-slate-300 bg-white shadow-lg">
              <button
                v-for="(area, index) in filteredAreas"
                :key="area.id"
                type="button"
                role="option"
                :aria-selected="String(area.id) === String(form.area)"
                class="flex w-full items-center px-2 py-1.5 text-left text-[12px] cursor-pointer"
                :class="index === areaHighlight ? 'bg-blue-50 text-blue-800' : 'text-slate-700 hover:bg-slate-50'"
                @mousedown.prevent="selectArea(area)"
                @mouseenter="areaHighlight = index"
              >
                {{ area.area_name }}
              </button>
              <div v-if="!filteredAreas.length" class="px-2 py-2 text-[11px] text-slate-400">No area found</div>
            </div>
          </div>
        </div>
        <div class="flex items-center gap-2">
          <label class="w-[92px] shrink-0 text-right text-[10.5px] font-bold text-blue-800">Phone</label>
          <input v-model="form.phone" type="tel" placeholder="Phone" class="h-7 w-full rounded-[3px] border border-slate-400 bg-white px-2 text-[12px] outline-none focus:border-blue-700" />
        </div>
        <div class="flex items-center gap-2">
          <label class="w-[92px] shrink-0 text-right text-[10.5px] font-bold text-blue-800">Mobile</label>
          <input v-model="form.mobile" type="tel" placeholder="Mobile" class="h-7 w-full rounded-[3px] border border-slate-400 bg-white px-2 text-[12px] outline-none focus:border-blue-700" />
        </div>
        <div class="flex items-center gap-2">
          <label class="w-[92px] shrink-0 text-right text-[10.5px] font-bold text-blue-800">Contact Person</label>
          <input v-model="form.contact_person" type="text" placeholder="Contact person" class="h-7 w-full rounded-[3px] border border-slate-400 bg-white px-2 text-[12px] outline-none focus:border-blue-700" />
        </div>
        <div class="flex items-center gap-2">
          <label class="w-[92px] shrink-0 text-right text-[10.5px] font-bold text-blue-800">Email</label>
          <input v-model="form.email" type="email" placeholder="email@company.com" class="h-7 w-full rounded-[3px] border border-slate-400 bg-white px-2 text-[12px] outline-none focus:border-blue-700" />
        </div>
        <div class="flex items-center gap-2">
          <label class="w-[92px] shrink-0 text-right text-[10.5px] font-bold text-blue-800">Previous Due</label>
          <input v-model="form.previous_due" type="number" min="0" step="0.01" class="h-7 w-full rounded-[3px] border border-slate-400 bg-white px-2 text-[12px] outline-none focus:border-blue-700" />
        </div>
      </div>

      <div class="mt-3 flex items-center justify-between border-t border-slate-100 pt-3">
        <p class="text-[10.5px] text-slate-400">All fields are branch-wise and previous due is saved for this party.</p>
        <div class="flex items-center gap-2">
          <button v-if="isEditing" type="button" @click="resetForm" class="inline-flex h-8 items-center rounded-lg border border-slate-200 bg-white px-3 text-[11.5px] font-semibold text-slate-600 hover:bg-slate-50 cursor-pointer">Cancel</button>
          <button type="submit" :disabled="saving" class="inline-flex h-8 items-center rounded-lg bg-gradient-to-r from-blue-500 to-indigo-600 px-4 text-[11.5px] font-bold text-white shadow-md shadow-indigo-500/30 disabled:opacity-60 cursor-pointer">
            {{ saving ? "Saving..." : (isEditing ? "Update Entry" : "Save Entry") }}
          </button>
        </div>
      </div>
    </form>

    <div class="overflow-hidden rounded-xl border border-slate-200 bg-white shadow-sm">
      <div class="flex items-center justify-between border-b border-slate-200 bg-slate-50/70 px-3 py-2">
        <div class="flex items-center gap-2">
          <p class="text-[12px] font-extrabold text-slate-800">{{ config.singular }} List</p>
          <span class="rounded bg-slate-200/70 px-1.5 py-0.5 text-[10px] font-bold text-slate-600">{{ rows.length }}</span>
          <span class="rounded bg-emerald-100 px-1.5 py-0.5 text-[10px] font-bold text-emerald-700">{{ activeCount }} Active</span>
        </div>
        <button type="button" @click="load" class="inline-flex h-6 items-center rounded border border-slate-300 bg-white px-2 text-[10px] font-semibold text-slate-600 hover:bg-slate-50 cursor-pointer">Refresh</button>
      </div>
      <div class="overflow-x-auto">
        <table class="min-w-full border-collapse border border-slate-300 text-left text-[11px]">
          <thead>
            <tr class="bg-slate-100 text-[10px] font-bold uppercase text-slate-700">
              <th class="w-9 border border-slate-300 px-1 py-1 text-center">#</th>
              <th class="border border-slate-300 px-2 py-1">Code</th>
              <th class="border border-slate-300 px-2 py-1">Name</th>
              <th class="border border-slate-300 px-2 py-1">Owner</th>
              <th class="border border-slate-300 px-2 py-1">Area</th>
              <th class="border border-slate-300 px-2 py-1">Mobile</th>
              <th class="border border-slate-300 px-2 py-1 text-right">Previous Due</th>
              <th class="border border-slate-300 px-2 py-1">Status</th>
              <th class="w-20 border border-slate-300 px-2 py-1 text-right">Action</th>
            </tr>
          </thead>
          <tbody>
            <tr v-if="loading"><td colspan="9" class="border border-slate-300 px-2 py-4 text-center text-slate-400">Loading...</td></tr>
            <tr v-else-if="rows.length === 0"><td colspan="9" class="border border-slate-300 px-2 py-4 text-center text-slate-400">No {{ config.singular.toLowerCase() }} found.</td></tr>
            <tr v-for="(row, index) in rows" :key="row.id" class="hover:bg-blue-50/60" :class="editingId === row.id ? 'bg-amber-50/70' : 'bg-white'">
              <td class="border border-slate-300 px-1 py-[3px] text-center text-slate-500">{{ index + 1 }}</td>
              <td class="border border-slate-300 px-2 py-[3px] font-bold text-slate-700">{{ row[config.codeField] }}</td>
              <td class="border border-slate-300 px-2 py-[3px] font-semibold text-slate-900">{{ row[config.nameField] }}</td>
              <td class="border border-slate-300 px-2 py-[3px] text-slate-600">{{ row.owner_name || "-" }}</td>
              <td class="border border-slate-300 px-2 py-[3px] text-slate-600">{{ row.area_name || "-" }}</td>
              <td class="border border-slate-300 px-2 py-[3px] text-slate-600 whitespace-nowrap">{{ row.mobile || "-" }}</td>
              <td class="border border-slate-300 px-2 py-[3px] text-right font-semibold text-slate-700">{{ Number(row.previous_due || 0).toLocaleString(undefined, { minimumFractionDigits: 2, maximumFractionDigits: 2 }) }}</td>
              <td class="border border-slate-300 px-2 py-[3px]">
                <span class="rounded px-1.5 py-[1px] text-[9px] font-bold" :class="row.is_active ? 'bg-emerald-100 text-emerald-700' : 'bg-slate-100 text-slate-500'">{{ row.is_active ? "Active" : "Inactive" }}</span>
              </td>
              <td class="border border-slate-300 px-2 py-[3px]">
                <div class="flex justify-end gap-1">
                  <button type="button" @click="editRow(row)" title="Edit" class="inline-flex h-6 w-6 items-center justify-center rounded border border-blue-200 bg-blue-50 text-blue-600 hover:bg-blue-600 hover:text-white cursor-pointer">
                    <svg class="h-3 w-3" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M12 20h9"/><path d="M16.5 3.5a2.1 2.1 0 0 1 3 3L7 19l-4 1 1-4Z"/></svg>
                  </button>
                  <button type="button" @click="removeRow(row)" title="Delete" class="inline-flex h-6 w-6 items-center justify-center rounded border border-rose-200 bg-rose-50 text-rose-600 hover:bg-rose-600 hover:text-white cursor-pointer">
                    <svg class="h-3 w-3" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M3 6h18M19 6l-1 14H6L5 6M9 6V4h6v2"/></svg>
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
        <Transition name="toast">
          <div v-if="toast.show" class="flex max-w-[360px] items-start gap-2 rounded-xl border bg-white/95 px-3.5 py-2.5 shadow-xl" :class="toast.type === 'success' ? 'border-emerald-200' : 'border-rose-200'">
            <span class="mt-0.5 flex h-4 w-4 shrink-0 items-center justify-center rounded-full text-[10px] font-black text-white" :class="toast.type === 'success' ? 'bg-emerald-500' : 'bg-rose-500'">{{ toast.type === "success" ? "✓" : "!" }}</span>
            <div class="min-w-0">
              <p class="text-[11px] font-extrabold text-slate-800">{{ toast.title }}</p>
              <p class="truncate text-[10.5px] text-slate-500">{{ toast.message }}</p>
            </div>
          </div>
        </Transition>
      </div>
    </Teleport>
  </div>
</template>

<style scoped>
.toast-enter-active,
.toast-leave-active { transition: all 0.25s ease; }
.toast-enter-from,
.toast-leave-to { opacity: 0; transform: translateY(-10px); }
</style>
