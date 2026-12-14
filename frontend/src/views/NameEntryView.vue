<script setup>
import { computed, onMounted, reactive, ref, watch } from "vue";
import { useRoute } from "vue-router";
import PosIcon from "@/components/PosIcon.vue";
import {
  createNameEntry,
  deleteNameEntry,
  fetchNameEntries,
  updateNameEntry,
} from "@/services/api";
import { useAppStore } from "@/stores/app";

const route = useRoute();
const appStore = useAppStore();

const entryConfig = {
  categories: { title: "Category Entry", label: "Category", field: "category_name" },
  units: { title: "Unit Entry", label: "Unit", field: "unit_name" },
  areas: { title: "Area Entry", label: "Area", field: "area_name" },
};

const config = computed(() => entryConfig[route.meta.resource] || entryConfig.areas);
const field = computed(() => config.value.field);
const rows = ref([]);
const form = reactive({ name: "" });
const editingId = ref(null);
const loading = ref(false);
const saving = ref(false);
const error = ref("");
const toast = reactive({ show: false, type: "success", title: "", message: "" });
let toastTimer = null;

const branchId = computed(() => appStore.currentBranchId);
const currentBranch = computed(
  () =>
    appStore.branches.find(
      (b) => String(b.id) === String(appStore.currentBranchId ?? "")
    ) || null
);
const isEditing = computed(() => editingId.value !== null);

function showToast(type, title, message) {
  toast.type = type;
  toast.title = title;
  toast.message = message;
  toast.show = true;
  if (toastTimer) clearTimeout(toastTimer);
  toastTimer = setTimeout(() => {
    toast.show = false;
  }, 2600);
}

function resetForm() {
  form.name = "";
  editingId.value = null;
  error.value = "";
}

async function load() {
  if (!branchId.value) {
    rows.value = [];
    error.value = "No active branch selected.";
    return;
  }
  loading.value = true;
  error.value = "";
  try {
    const list = await fetchNameEntries(route.meta.resource, branchId.value);
    rows.value = Array.isArray(list) ? list : [];
  } catch (e) {
    rows.value = [];
    error.value = e?.response?.data?.detail || "Could not load entries.";
  } finally {
    loading.value = false;
  }
}

async function save() {
  const name = form.name.trim();
  if (!name) {
    showToast("error", "Validation", `${config.value.label} name is required.`);
    return;
  }
  if (!branchId.value) {
    showToast("error", "Validation", "No active branch selected.");
    return;
  }
  saving.value = true;
  error.value = "";
  try {
    const payload = { [field.value]: name, branch: branchId.value };
    if (isEditing.value) {
      await updateNameEntry(route.meta.resource, editingId.value, payload);
    } else {
      await createNameEntry(route.meta.resource, payload);
    }
    showToast(
      "success",
      isEditing.value ? "Updated" : "Saved",
      `${name} ${isEditing.value ? "updated" : "added"} successfully.`
    );
    resetForm();
    await load();
  } catch (e) {
    const data = e?.response?.data;
    const message =
      (data && typeof data === "object" && data[field.value]?.[0]) ||
      data?.detail ||
      "Could not save entry.";
    showToast("error", "Save failed", message);
  } finally {
    saving.value = false;
  }
}

function editRow(row) {
  editingId.value = row.id;
  form.name = row[field.value] || "";
  error.value = "";
}

async function removeRow(row) {
  if (!window.confirm(`Delete "${row[field.value]}"?`)) return;
  try {
    await deleteNameEntry(route.meta.resource, row.id);
    if (editingId.value === row.id) resetForm();
    showToast("success", "Deleted", `${row[field.value]} removed.`);
    await load();
  } catch (e) {
    showToast(
      "error",
      "Delete failed",
      e?.response?.data?.detail || "Could not delete entry."
    );
  }
}

watch([() => route.meta.resource, branchId], () => {
  resetForm();
  load();
});

onMounted(async () => {
  if (!appStore.branches.length) await appStore.loadBranches();
  await load();
});
</script>

<template>
  <div class="space-y-3">
    <div class="flex flex-col gap-2 rounded-xl border border-slate-200 bg-white/80 px-3.5 py-2 shadow-sm backdrop-blur sm:flex-row sm:items-center sm:justify-between">
      <div class="flex items-center gap-2.5 min-w-0">
        <span class="inline-flex h-9 w-9 shrink-0 items-center justify-center rounded-lg bg-gradient-to-br from-blue-500 to-indigo-600 text-white shadow-md shadow-indigo-500/30">
          <PosIcon name="administration" :size="17" />
        </span>
        <div class="min-w-0 leading-tight">
          <p class="truncate text-[14px] font-extrabold tracking-tight text-slate-900">{{ config.title }}</p>
          <p class="truncate text-[10.5px] text-slate-400">Administration &middot; Branch-wise {{ config.label.toLowerCase() }} setup</p>
        </div>
      </div>
      <span class="inline-flex h-7 max-w-[240px] items-center gap-1.5 truncate rounded-full bg-slate-100 px-2.5 text-[10px] font-bold text-slate-600 ring-1 ring-slate-200">
        <span class="h-1.5 w-1.5 shrink-0 rounded-full bg-emerald-500 animate-pulse"></span>
        <span class="truncate">{{ currentBranch?.branch_name || "No active branch" }}</span>
      </span>
    </div>

    <div v-if="error" class="flex items-start gap-2 rounded-xl border border-rose-200 bg-rose-50 px-3.5 py-2 text-[11.5px] font-semibold text-rose-700">
      <svg class="mt-0.5 h-4 w-4 shrink-0" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><circle cx="12" cy="12" r="9"/><path d="M12 8v5M12 16h.01"/></svg>
      <span class="break-all">{{ error }}</span>
    </div>

    <form class="relative rounded-xl border border-slate-200 bg-white/85 p-4 shadow-sm backdrop-blur" @submit.prevent="save">
      <div class="pointer-events-none absolute inset-x-0 top-0 h-1 rounded-t-xl bg-blue-600"></div>
      <div class="flex flex-col gap-2 sm:flex-row sm:items-end">
        <div class="min-w-0 flex-1">
          <label :for="`${route.meta.resource}-name`" class="mb-1 block text-[10px] font-bold uppercase tracking-wider text-slate-500">{{ config.label }} Name</label>
          <input :id="`${route.meta.resource}-name`" v-model="form.name" type="text" autocomplete="off" :placeholder="`Enter ${config.label.toLowerCase()} name`"
            class="h-9 w-full rounded-lg border border-slate-300 bg-white px-3 text-[12px] font-semibold text-slate-800 placeholder:text-slate-400 outline-none transition-all focus:border-blue-500 focus:ring-2 focus:ring-blue-200" />
        </div>
        <div class="flex shrink-0 items-center gap-2">
          <button v-if="isEditing" type="button" @click="resetForm" class="inline-flex h-9 items-center rounded-lg border border-slate-200 bg-white px-3 text-[11.5px] font-semibold text-slate-600 transition-colors hover:bg-slate-50 cursor-pointer">Cancel</button>
          <button type="submit" :disabled="saving" class="inline-flex h-9 items-center gap-1.5 rounded-lg bg-gradient-to-r from-blue-500 to-indigo-600 px-4 text-[11.5px] font-bold text-white shadow-md shadow-indigo-500/30 transition-all hover:from-blue-600 hover:to-indigo-700 disabled:opacity-60 disabled:cursor-not-allowed cursor-pointer">
            <svg v-if="!saving" class="h-3.5 w-3.5" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><path d="M5 12l5 5L20 7"/></svg>
            <svg v-else class="h-3.5 w-3.5 animate-spin" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 3a9 9 0 1 0 9 9" stroke-linecap="round"/></svg>
            {{ saving ? "Saving..." : isEditing ? "Update" : "Save" }}
          </button>
        </div>
      </div>
    </form>

    <div class="rounded-xl border border-slate-200 bg-white/85 shadow-sm backdrop-blur">
      <div class="flex items-center justify-between border-b border-slate-100 px-3.5 py-2">
        <div class="flex items-center gap-2">
          <p class="text-[12px] font-extrabold text-slate-800">{{ config.label }} List</p>
          <span class="rounded bg-slate-100 px-1.5 py-0.5 text-[10px] font-bold text-slate-500">{{ rows.length }}</span>
        </div>
        <button type="button" @click="load" class="inline-flex h-6 items-center gap-1 rounded border border-slate-300 bg-white px-2 text-[10px] font-semibold text-slate-600 hover:bg-slate-50 cursor-pointer">Refresh</button>
      </div>
      <div class="overflow-x-auto">
        <table class="min-w-full border-collapse border border-slate-200 text-left text-[11px]">
          <thead>
            <tr class="bg-slate-50 text-[10px] font-bold uppercase tracking-[0.02em] text-slate-600">
              <th class="w-12 border border-slate-200 px-2 py-0.5 text-center font-bold">#</th>
              <th class="border border-slate-200 px-2 py-0.5 font-bold">{{ config.label }} Name</th>
              <th class="w-24 border border-slate-200 px-2 py-0.5 font-bold text-right">Action</th>
            </tr>
          </thead>
          <tbody>
            <tr v-if="loading"><td colspan="3" class="border border-slate-200 px-2 py-4 text-center text-[11px] text-slate-400">Loading...</td></tr>
            <tr v-else-if="rows.length === 0"><td colspan="3" class="border border-slate-200 px-2 py-4 text-center text-[11px] text-slate-400">No {{ config.label.toLowerCase() }} found.</td></tr>
            <tr v-for="(row, index) in rows" :key="row.id" class="transition-colors hover:bg-blue-50/60" :class="editingId === row.id ? 'bg-amber-50/70' : 'bg-white'">
              <td class="border border-slate-200 px-2 py-[3px] text-center text-slate-400">{{ index + 1 }}</td>
              <td class="border border-slate-200 px-2 py-[3px] font-semibold text-slate-800">{{ row[field] }}</td>
              <td class="border border-slate-200 px-2 py-[3px]">
                <div class="flex items-center justify-end gap-1">
                  <button type="button" @click="editRow(row)" title="Edit" aria-label="Edit"
                    class="inline-flex h-6 w-6 items-center justify-center rounded border border-blue-200 bg-blue-50 text-blue-600 transition-colors hover:bg-blue-600 hover:border-blue-600 hover:text-white cursor-pointer">
                    <svg class="h-3 w-3" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M12 20h9"/><path d="M16.5 3.5a2.1 2.1 0 0 1 3 3L7 19l-4 1 1-4Z"/></svg>
                  </button>
                  <button type="button" @click="removeRow(row)" title="Delete" aria-label="Delete"
                    class="inline-flex h-6 w-6 items-center justify-center rounded border border-rose-200 bg-rose-50 text-rose-600 transition-colors hover:bg-rose-600 hover:text-white cursor-pointer">
                    <svg class="h-3 w-3" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M3 6h18"/><path d="M19 6l-1 14H6L5 6"/><path d="M9 6V4h6v2"/><path d="M10 11v5M14 11v5"/></svg>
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
          <div v-if="toast.show" class="flex max-w-[360px] items-start gap-2 rounded-xl border bg-white/95 px-3.5 py-2.5 shadow-xl backdrop-blur"
            :class="toast.type === 'success' ? 'border-emerald-200' : 'border-rose-200'">
            <span class="mt-0.5 flex h-4 w-4 shrink-0 items-center justify-center rounded-full text-[10px] font-black text-white"
              :class="toast.type === 'success' ? 'bg-emerald-500' : 'bg-rose-500'">
              {{ toast.type === "success" ? "✓" : "!" }}
            </span>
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
