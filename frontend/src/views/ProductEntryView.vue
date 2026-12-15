<script setup>
import { computed, onBeforeUnmount, onMounted, reactive, ref, watch } from "vue";
import PosIcon from "@/components/PosIcon.vue";
import {
  createProduct,
  deleteProduct,
  fetchNameEntries,
  fetchProductNextCode,
  fetchProducts,
  updateProduct,
} from "@/services/api";
import { useAppStore } from "@/stores/app";

const appStore = useAppStore();
const branchId = computed(() => appStore.currentBranchId);
const currentBranch = computed(
  () =>
    appStore.branches.find(
      (b) => String(b.id) === String(appStore.currentBranchId ?? "")
    ) || null
);

const emptyForm = () => ({
  product_code: "",
  category: "",
  product_name: "",
  unit: "",
  vat_percent: "0",
  reorder_level: "0",
  purchase_rate: "0",
  sale_rate: "0",
  wholesale_rate: "0",
  is_service: false,
  is_serial: false,
  is_active: true,
});

const form = reactive(emptyForm());
const categories = ref([]);
const units = ref([]);
const rows = ref([]);
const total = ref(0);
const page = ref(1);
const pageSize = ref(25);
const search = ref("");
const statusFilter = ref("all");
const serialFilter = ref("all");
const categoryFilter = ref("");
const editingId = ref(null);
const loading = ref(false);
const metaLoading = ref(false);
const saving = ref(false);
const error = ref("");
const imageFile = ref(null);
const imageInput = ref(null);
const imagePreview = ref("");
const existingImageUrl = ref("");
const imageCleared = ref(false);
const toast = reactive({ show: false, type: "success", title: "", message: "" });
let toastTimer = null;
let searchTimer = null;
let productRequestId = 0;

const isEditing = computed(() => editingId.value !== null);
const initials = computed(() => {
  const name = (form.product_name || "Product").trim();
  return (
    name
      .split(/\s+/)
      .filter(Boolean)
      .slice(0, 2)
      .map((part) => part[0]?.toUpperCase())
      .join("") || "PD"
  );
});
const totalPages = computed(() => Math.max(1, Math.ceil(total.value / pageSize.value)));
const pageNumbers = computed(() => {
  const current = page.value;
  const last = totalPages.value;
  const start = Math.max(1, Math.min(current - 2, last - 4));
  const end = Math.min(last, Math.max(5, start + 4));
  const numbers = [];
  for (let n = start; n <= end; n += 1) numbers.push(n);
  return numbers;
});
const showingFrom = computed(() =>
  total.value === 0 ? 0 : (page.value - 1) * pageSize.value + 1
);
const showingTo = computed(() => Math.min(page.value * pageSize.value, total.value));
const activeOnPage = computed(() => rows.value.filter((row) => row.is_active).length);

function createCombo(options, getSelectedId, setSelectedId, labelKey, id) {
  const query = ref("");
  const open = ref(false);
  const highlight = ref(0);
  const wrapper = ref(null);
  const input = ref(null);

  const selectedName = computed(() => {
    const selected = options.value.find(
      (option) => String(option.id) === String(getSelectedId())
    );
    return selected?.[labelKey] || "";
  });

  const filtered = computed(() => {
    const term = query.value.trim().toLowerCase();
    if (!term) return options.value;
    return options.value.filter((option) =>
      String(option[labelKey] || "").toLowerCase().includes(term)
    );
  });

  function sync() {
    query.value = selectedName.value;
    highlight.value = 0;
  }

  function openSelect() {
    open.value = true;
    const selectedIndex = filtered.value.findIndex(
      (option) => String(option.id) === String(getSelectedId())
    );
    highlight.value = selectedIndex >= 0 ? selectedIndex : 0;
  }

  function close() {
    open.value = false;
    sync();
  }

  function toggle() {
    if (open.value) {
      close();
    } else {
      openSelect();
      input.value?.focus();
    }
  }

  function select(option) {
    setSelectedId(option.id);
    query.value = option[labelKey] || "";
    open.value = false;
  }

  function clear() {
    setSelectedId("");
    query.value = "";
    highlight.value = 0;
    open.value = true;
    input.value?.focus();
  }

  function handleInput() {
    open.value = true;
    highlight.value = 0;
  }

  function handleKeydown(event) {
    if (event.key === "ArrowDown") {
      event.preventDefault();
      if (!open.value) {
        openSelect();
        return;
      }
      if (filtered.value.length) {
        highlight.value = (highlight.value + 1) % filtered.value.length;
      }
    } else if (event.key === "ArrowUp") {
      event.preventDefault();
      if (!open.value) {
        openSelect();
        return;
      }
      if (filtered.value.length) {
        highlight.value =
          (highlight.value - 1 + filtered.value.length) % filtered.value.length;
      }
    } else if (event.key === "Enter") {
      if (open.value) {
        event.preventDefault();
        const option = filtered.value[highlight.value];
        if (option) select(option);
      }
    } else if (event.key === "Escape") {
      if (open.value) {
        event.preventDefault();
        close();
      }
    } else if (event.key === "Tab" && open.value) {
      close();
    }
  }

  function handleOutside(event) {
    if (open.value && wrapper.value && !wrapper.value.contains(event.target)) {
      close();
    }
  }

  watch([options, getSelectedId], () => {
    if (!open.value) sync();
  });

  return {
    query,
    open,
    highlight,
    wrapper,
    input,
    selectedName,
    filtered,
    id,
    sync,
    openSelect,
    close,
    toggle,
    select,
    clear,
    handleInput,
    handleKeydown,
    handleOutside,
  };
}

const {
  query: categoryQuery,
  open: categoryOpen,
  highlight: categoryHighlight,
  wrapper: categoryWrapper,
  input: categoryInput,
  filtered: categoryFiltered,
  sync: categorySync,
  openSelect: categoryOpenSelect,
  close: categoryClose,
  toggle: categoryToggle,
  select: categorySelect,
  clear: categoryClear,
  handleInput: categoryHandleInput,
  handleKeydown: categoryHandleKeydown,
  handleOutside: categoryHandleOutside,
} = createCombo(
  categories,
  () => form.category,
  (value) => { form.category = value; },
  "category_name",
  "category-options"
);

const {
  query: unitQuery,
  open: unitOpen,
  highlight: unitHighlight,
  wrapper: unitWrapper,
  input: unitInput,
  filtered: unitFiltered,
  sync: unitSync,
  openSelect: unitOpenSelect,
  close: unitClose,
  toggle: unitToggle,
  select: unitSelect,
  clear: unitClear,
  handleInput: unitHandleInput,
  handleKeydown: unitHandleKeydown,
  handleOutside: unitHandleOutside,
} = createCombo(
  units,
  () => form.unit,
  (value) => { form.unit = value; },
  "unit_name",
  "unit-options"
);

function showToast(type, title, message) {
  toast.type = type;
  toast.title = title;
  toast.message = message;
  toast.show = true;
  if (toastTimer) clearTimeout(toastTimer);
  toastTimer = setTimeout(() => { toast.show = false; }, 2800);
}

function money(value) {
  return Number(value || 0).toLocaleString(undefined, {
    minimumFractionDigits: 2,
    maximumFractionDigits: 2,
  });
}

function releasePreview() {
  if (imagePreview.value && imagePreview.value.startsWith("blob:")) {
    URL.revokeObjectURL(imagePreview.value);
  }
}

function onImageChange(event) {
  const file = event.target.files?.[0];
  if (!file) return;
  releasePreview();
  imageFile.value = file;
  imageCleared.value = false;
  imagePreview.value = URL.createObjectURL(file);
}

function removeImage() {
  releasePreview();
  imageFile.value = null;
  imageCleared.value = true;
  imagePreview.value = "";
  if (imageInput.value) imageInput.value.value = "";
}

async function fetchCode(silent = false) {
  if (!branchId.value) {
    form.product_code = "";
    return;
  }
  try {
    form.product_code = await fetchProductNextCode(branchId.value);
  } catch {
    form.product_code = "";
    if (!silent) showToast("error", "Code failed", "Could not generate product code.");
  }
}

async function resetForm(fetchNewCode = true) {
  categoryClose();
  unitClose();
  releasePreview();
  Object.assign(form, emptyForm());
  editingId.value = null;
  imageFile.value = null;
  imagePreview.value = "";
  existingImageUrl.value = "";
  imageCleared.value = false;
  if (imageInput.value) imageInput.value.value = "";
  categorySync();
  unitSync();
  error.value = "";
  if (fetchNewCode) await fetchCode(true);
}

async function loadMeta() {
  if (!branchId.value) {
    categories.value = [];
    units.value = [];
    return;
  }
  metaLoading.value = true;
  try {
    const [categoryRows, unitRows] = await Promise.all([
      fetchNameEntries("categories", branchId.value),
      fetchNameEntries("units", branchId.value),
    ]);
    categories.value = Array.isArray(categoryRows) ? categoryRows : [];
    units.value = Array.isArray(unitRows) ? unitRows : [];
  } catch {
    categories.value = [];
    units.value = [];
  } finally {
    metaLoading.value = false;
  }
}

async function loadProducts() {
  if (!branchId.value) {
    rows.value = [];
    total.value = 0;
    error.value = "No active branch selected.";
    return;
  }
  const requestId = ++productRequestId;
  loading.value = true;
  error.value = "";
  try {
    const data = await fetchProducts({
      branch: branchId.value,
      q: search.value.trim() || undefined,
      category: categoryFilter.value || undefined,
      is_active: statusFilter.value === "all" ? undefined : statusFilter.value,
      is_serial: serialFilter.value === "all" ? undefined : serialFilter.value,
      page: page.value,
      page_size: pageSize.value,
      ordering: "-created_at",
    });
    if (requestId !== productRequestId) return;
    rows.value = Array.isArray(data?.results) ? data.results : [];
    total.value = Number(data?.count) || 0;
    if (page.value > totalPages.value) {
      page.value = totalPages.value;
      await loadProducts();
    }
  } catch (e) {
    if (requestId !== productRequestId) return;
    rows.value = [];
    total.value = 0;
    error.value = e?.response?.data?.detail || "Could not load products.";
  } finally {
    if (requestId === productRequestId) loading.value = false;
  }
}

function buildPayload() {
  const payload = new FormData();
  payload.append("branch", branchId.value);
  payload.append("product_code", form.product_code.trim());
  payload.append("category", form.category);
  payload.append("product_name", form.product_name.trim());
  payload.append("unit", form.unit);
  payload.append("vat_percent", form.vat_percent === "" ? "0" : form.vat_percent);
  payload.append("reorder_level", form.reorder_level === "" ? "0" : form.reorder_level);
  payload.append("purchase_rate", form.purchase_rate === "" ? "0" : form.purchase_rate);
  payload.append("sale_rate", form.sale_rate === "" ? "0" : form.sale_rate);
  payload.append("wholesale_rate", form.wholesale_rate === "" ? "0" : form.wholesale_rate);
  payload.append("is_service", form.is_service ? "true" : "false");
  payload.append("is_serial", form.is_serial ? "true" : "false");
  payload.append("is_active", form.is_active ? "true" : "false");
  if (imageFile.value) {
    payload.append("image", imageFile.value);
  } else if (isEditing.value && imageCleared.value) {
    payload.append("image", "");
  }
  return payload;
}

async function save() {
  if (!branchId.value) {
    showToast("error", "Validation", "No active branch selected.");
    return;
  }
  if (!form.product_name.trim() || !form.category || !form.unit) {
    showToast("error", "Validation", "Product name, category and unit are required.");
    return;
  }
  if (!form.product_code.trim()) await fetchCode(true);

  saving.value = true;
  try {
    const payload = buildPayload();
    const name = form.product_name.trim();
    if (isEditing.value) {
      await updateProduct(editingId.value, payload);
    } else {
      await createProduct(payload);
    }
    showToast(
      "success",
      isEditing.value ? "Updated" : "Saved",
      `${name} ${isEditing.value ? "updated" : "added"} successfully.`
    );
    await resetForm();
    page.value = 1;
    await loadProducts();
  } catch (e) {
    const data = e?.response?.data;
    let message = data?.detail || "Could not save product.";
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
  categoryClose();
  unitClose();
  editingId.value = row.id;
  form.product_code = row.product_code || "";
  form.category = row.category ?? "";
  form.product_name = row.product_name || "";
  form.unit = row.unit ?? "";
  form.vat_percent = row.vat_percent ?? "0";
  form.reorder_level = row.reorder_level ?? "0";
  form.purchase_rate = row.purchase_rate ?? "0";
  form.sale_rate = row.sale_rate ?? "0";
  form.wholesale_rate = row.wholesale_rate ?? "0";
  form.is_service = Boolean(row.is_service);
  form.is_serial = Boolean(row.is_serial);
  form.is_active = Boolean(row.is_active);
  releasePreview();
  imageFile.value = null;
  imageCleared.value = false;
  existingImageUrl.value = row.image_url || "";
  imagePreview.value = existingImageUrl.value;
  if (imageInput.value) imageInput.value.value = "";
  categorySync();
  unitSync();
  window.scrollTo({ top: 0, behavior: "smooth" });
}

async function removeRow(row) {
  if (!window.confirm(`Delete "${row.product_name}"?`)) return;
  try {
    await deleteProduct(row.id);
    if (editingId.value === row.id) await resetForm();
    showToast("success", "Deleted", `${row.product_name} removed.`);
    await loadProducts();
  } catch (e) {
    showToast(
      "error",
      "Delete failed",
      e?.response?.data?.detail || "Could not delete product."
    );
  }
}

function goToPage(number) {
  const target = Math.max(1, Math.min(number, totalPages.value));
  if (target === page.value) return;
  page.value = target;
  loadProducts();
}

function handleDocumentMousedown(event) {
  categoryHandleOutside(event);
  unitHandleOutside(event);
}

watch([search, statusFilter, serialFilter, categoryFilter, pageSize], () => {
  page.value = 1;
  if (searchTimer) clearTimeout(searchTimer);
  searchTimer = setTimeout(loadProducts, 250);
});

watch(branchId, async () => {
  await resetForm();
  await Promise.all([loadMeta(), loadProducts()]);
});

onMounted(async () => {
  document.addEventListener("mousedown", handleDocumentMousedown);
  if (!appStore.branches.length) await appStore.loadBranches();
  await resetForm();
  await Promise.all([loadMeta(), loadProducts()]);
});

onBeforeUnmount(() => {
  document.removeEventListener("mousedown", handleDocumentMousedown);
  if (toastTimer) clearTimeout(toastTimer);
  if (searchTimer) clearTimeout(searchTimer);
  releasePreview();
});
</script>

<template>
  <div class="space-y-3">
    <div class="flex flex-col gap-2 rounded-xl border border-slate-200 bg-white/80 px-3.5 py-2 shadow-sm backdrop-blur sm:flex-row sm:items-center sm:justify-between">
      <div class="flex items-center gap-2.5 min-w-0">
        <span class="inline-flex h-9 w-9 shrink-0 items-center justify-center rounded-lg bg-gradient-to-br from-blue-500 to-indigo-600 text-white shadow-md shadow-indigo-500/30">
          <PosIcon name="package" :size="17" />
        </span>
        <div class="min-w-0 leading-tight">
          <p class="truncate text-[14px] font-extrabold tracking-tight text-slate-900">Product Entry</p>
          <p class="truncate text-[10.5px] text-slate-400">Administration &middot; Branch-wise product catalog with pricing and tax</p>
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

    <form class="relative rounded-xl border border-[#8fd4f5] bg-[#aee2ff] p-4 shadow-sm backdrop-blur" @submit.prevent="save">
      <div class="pointer-events-none absolute inset-x-0 top-0 h-1 rounded-t-xl bg-blue-600"></div>

      <div class="flex flex-wrap items-center gap-3 border-b border-slate-100 pb-3">
        <div class="relative flex h-14 w-14 shrink-0 items-center justify-center overflow-hidden rounded-xl border border-slate-200 bg-gradient-to-br from-slate-50 to-slate-100 shadow-inner">
          <img v-if="imagePreview" :src="imagePreview" alt="Product preview" class="h-full w-full object-cover" />
          <span v-else class="text-sm font-extrabold text-slate-400">{{ initials }}</span>
        </div>
        <div class="min-w-0">
          <p class="truncate text-[13px] font-extrabold text-slate-800">{{ form.product_name || "New Product" }}</p>
          <p class="truncate text-[10.5px] text-slate-400">{{ form.product_code || "Generating code..." }} &middot; Product</p>
        </div>
        <div class="ml-auto flex flex-wrap items-center gap-2">
          <label class="inline-flex items-center gap-1.5 rounded-lg border border-slate-200 bg-white px-2 py-1 text-[11px] font-semibold text-slate-700 cursor-pointer">
            <input v-model="form.is_service" type="checkbox" class="h-3.5 w-3.5 rounded border-slate-300 text-blue-600 focus:ring-blue-400" />
            Is Service
          </label>
          <label class="inline-flex items-center gap-1.5 rounded-lg border border-slate-200 bg-white px-2 py-1 text-[11px] font-semibold text-slate-700 cursor-pointer">
            <input v-model="form.is_serial" type="checkbox" class="h-3.5 w-3.5 rounded border-slate-300 text-violet-600 focus:ring-violet-400" />
            Is Serial
          </label>
          <label class="inline-flex items-center gap-1.5 rounded-lg border border-slate-200 bg-white px-2 py-1 text-[11px] font-semibold text-slate-700 cursor-pointer">
            <input v-model="form.is_active" type="checkbox" class="h-3.5 w-3.5 rounded border-slate-300 text-emerald-500 focus:ring-emerald-400" />
            Is Active
          </label>
          <span v-if="isEditing" class="rounded-full bg-amber-50 px-2 py-0.5 text-[10px] font-bold text-amber-700 ring-1 ring-amber-200">Editing #{{ editingId }}</span>
        </div>
      </div>

      <div class="mt-3 grid grid-cols-1 gap-x-5 gap-y-2 md:grid-cols-2 xl:grid-cols-3">
        <div class="flex items-center gap-2">
          <label class="w-[92px] shrink-0 text-right text-[10.5px] font-bold text-blue-800">Product Code</label>
          <div class="flex flex-1 items-center gap-1">
            <input v-model="form.product_code" type="text" readonly class="h-7 w-full rounded-[3px] border border-slate-300 bg-slate-100 px-2 text-[12px] font-bold text-slate-700" />
            <button type="button" title="Generate new code" @click="fetchCode()" class="inline-flex h-7 w-7 shrink-0 items-center justify-center rounded-[3px] border border-slate-300 bg-white text-slate-500 hover:bg-slate-50 cursor-pointer">
              <svg class="h-3.5 w-3.5" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M20 11a8 8 0 1 0-2.3 5.7"/><path d="M20 5v6h-6"/></svg>
            </button>
          </div>
        </div>

        <div class="flex items-center gap-2">
          <label class="w-[92px] shrink-0 text-right text-[10.5px] font-bold text-blue-800">Category <span class="text-rose-500">*</span></label>
          <div ref="categoryWrapper" class="relative flex-1">
            <input
              ref="categoryInput"
              v-model="categoryQuery"
              type="text"
              autocomplete="off"
              role="combobox"
              aria-autocomplete="list"
              aria-controls="category-options"
              :aria-expanded="categoryOpen"
              :placeholder="metaLoading ? 'Loading...' : 'Search category'"
              class="h-7 w-full rounded-[3px] border border-slate-400 bg-white px-2 pr-11 text-[12px] outline-none focus:border-blue-700"
              @focus="categoryOpenSelect"
              @click="categoryOpenSelect"
              @input="categoryHandleInput"
              @keydown="categoryHandleKeydown"
            />
            <button v-if="categoryQuery" type="button" tabindex="-1" title="Clear category" class="absolute right-6 top-1/2 flex h-5 w-5 -translate-y-1/2 items-center justify-center rounded text-slate-400 hover:bg-slate-100 cursor-pointer" @mousedown.prevent="categoryClear">
              <svg class="h-3 w-3" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M18 6 6 18M6 6l12 12"/></svg>
            </button>
            <button type="button" tabindex="-1" class="absolute right-1 top-1/2 flex h-5 w-5 -translate-y-1/2 items-center justify-center rounded text-slate-500 hover:bg-slate-100 cursor-pointer" @click="categoryToggle">
              <svg class="h-3 w-3 transition-transform" :class="categoryOpen ? 'rotate-180' : ''" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="m6 9 6 6 6-6"/></svg>
            </button>
            <div v-if="categoryOpen" id="category-options" role="listbox" class="absolute left-0 right-0 top-full z-30 mt-1 max-h-52 overflow-auto rounded-[3px] border border-slate-300 bg-white shadow-lg">
              <button
                v-for="(option, index) in categoryFiltered"
                :key="option.id"
                type="button"
                role="option"
                :aria-selected="String(option.id) === String(form.category)"
                class="flex w-full items-center px-2 py-1.5 text-left text-[12px] cursor-pointer"
                :class="index === categoryHighlight ? 'bg-blue-50 text-blue-800' : 'text-slate-700 hover:bg-slate-50'"
                @mousedown.prevent="categorySelect(option)"
                @mouseenter="categoryHighlight = index"
              >
                {{ option.category_name }}
              </button>
              <div v-if="!categoryFiltered.length" class="px-2 py-2 text-[11px] text-slate-400">No category found</div>
            </div>
          </div>
        </div>

        <div class="flex items-center gap-2">
          <label class="w-[92px] shrink-0 text-right text-[10.5px] font-bold text-blue-800">Product Name <span class="text-rose-500">*</span></label>
          <input v-model="form.product_name" type="text" placeholder="Enter product name" class="h-7 w-full rounded-[3px] border border-slate-400 bg-white px-2 text-[12px] outline-none focus:border-blue-700 focus:ring-1 focus:ring-blue-300" />
        </div>

        <div class="flex items-center gap-2">
          <label class="w-[92px] shrink-0 text-right text-[10.5px] font-bold text-blue-800">Unit <span class="text-rose-500">*</span></label>
          <div ref="unitWrapper" class="relative flex-1">
            <input
              ref="unitInput"
              v-model="unitQuery"
              type="text"
              autocomplete="off"
              role="combobox"
              aria-autocomplete="list"
              aria-controls="unit-options"
              :aria-expanded="unitOpen"
              :placeholder="metaLoading ? 'Loading...' : 'Search unit'"
              class="h-7 w-full rounded-[3px] border border-slate-400 bg-white px-2 pr-11 text-[12px] outline-none focus:border-blue-700"
              @focus="unitOpenSelect"
              @click="unitOpenSelect"
              @input="unitHandleInput"
              @keydown="unitHandleKeydown"
            />
            <button v-if="unitQuery" type="button" tabindex="-1" title="Clear unit" class="absolute right-6 top-1/2 flex h-5 w-5 -translate-y-1/2 items-center justify-center rounded text-slate-400 hover:bg-slate-100 cursor-pointer" @mousedown.prevent="unitClear">
              <svg class="h-3 w-3" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M18 6 6 18M6 6l12 12"/></svg>
            </button>
            <button type="button" tabindex="-1" class="absolute right-1 top-1/2 flex h-5 w-5 -translate-y-1/2 items-center justify-center rounded text-slate-500 hover:bg-slate-100 cursor-pointer" @click="unitToggle">
              <svg class="h-3 w-3 transition-transform" :class="unitOpen ? 'rotate-180' : ''" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="m6 9 6 6 6-6"/></svg>
            </button>
            <div v-if="unitOpen" id="unit-options" role="listbox" class="absolute left-0 right-0 top-full z-30 mt-1 max-h-52 overflow-auto rounded-[3px] border border-slate-300 bg-white shadow-lg">
              <button
                v-for="(option, index) in unitFiltered"
                :key="option.id"
                type="button"
                role="option"
                :aria-selected="String(option.id) === String(form.unit)"
                class="flex w-full items-center px-2 py-1.5 text-left text-[12px] cursor-pointer"
                :class="index === unitHighlight ? 'bg-blue-50 text-blue-800' : 'text-slate-700 hover:bg-slate-50'"
                @mousedown.prevent="unitSelect(option)"
                @mouseenter="unitHighlight = index"
              >
                {{ option.unit_name }}
              </button>
              <div v-if="!unitFiltered.length" class="px-2 py-2 text-[11px] text-slate-400">No unit found</div>
            </div>
          </div>
        </div>

        <div class="flex items-center gap-2">
          <label class="w-[92px] shrink-0 text-right text-[10.5px] font-bold text-blue-800">Vat (%)</label>
          <input v-model="form.vat_percent" type="number" min="0" step="0.01" class="h-7 w-full rounded-[3px] border border-slate-400 bg-white px-2 text-[12px] outline-none focus:border-blue-700" />
        </div>

        <div class="flex items-center gap-2">
          <label class="w-[92px] shrink-0 text-right text-[10.5px] font-bold text-blue-800">Reorder Level</label>
          <input v-model="form.reorder_level" type="number" min="0" step="0.01" class="h-7 w-full rounded-[3px] border border-slate-400 bg-white px-2 text-[12px] outline-none focus:border-blue-700" />
        </div>

        <div class="flex items-center gap-2">
          <label class="w-[92px] shrink-0 text-right text-[10.5px] font-bold text-blue-800">Purchase Rate <span class="text-rose-500">*</span></label>
          <input v-model="form.purchase_rate" type="number" min="0" step="0.01" class="h-7 w-full rounded-[3px] border border-slate-400 bg-white px-2 text-[12px] outline-none focus:border-blue-700" />
        </div>

        <div class="flex items-center gap-2">
          <label class="w-[92px] shrink-0 text-right text-[10.5px] font-bold text-blue-800">Sale Rate <span class="text-rose-500">*</span></label>
          <input v-model="form.sale_rate" type="number" min="0" step="0.01" class="h-7 w-full rounded-[3px] border border-slate-400 bg-white px-2 text-[12px] outline-none focus:border-blue-700" />
        </div>

        <div class="flex items-center gap-2">
          <label class="w-[92px] shrink-0 text-right text-[10.5px] font-bold text-blue-800">Wholesale Rate</label>
          <input v-model="form.wholesale_rate" type="number" min="0" step="0.01" class="h-7 w-full rounded-[3px] border border-slate-400 bg-white px-2 text-[12px] outline-none focus:border-blue-700" />
        </div>

        <div class="flex items-center gap-2 md:col-span-2 xl:col-span-1">
          <label class="w-[92px] shrink-0 text-right text-[10.5px] font-bold text-blue-800">Product Image</label>
          <div class="flex flex-1 items-center gap-2">
            <input ref="imageInput" type="file" accept="image/*" class="hidden" @change="onImageChange" />
            <button type="button" @click="imageInput?.click()" class="inline-flex h-7 shrink-0 items-center rounded-[3px] border border-slate-300 bg-white px-2 text-[10.5px] font-semibold text-slate-600 hover:bg-slate-50 cursor-pointer">
              Choose Image
            </button>
            <span class="min-w-0 flex-1 truncate text-[10.5px] text-slate-500">
              {{ imageFile?.name || (existingImageUrl ? "Current image saved" : "No image selected") }}
            </span>
            <button v-if="imagePreview" type="button" @click="removeImage" class="shrink-0 text-[10px] font-bold text-rose-600 hover:underline cursor-pointer">Remove</button>
          </div>
        </div>
      </div>

      <div class="mt-3 flex items-center justify-between border-t border-slate-100 pt-3">
        <p class="text-[10.5px] text-slate-400">Product list is server-paged, so large catalogs stay fast.</p>
        <div class="flex items-center gap-2">
          <button v-if="isEditing" type="button" @click="resetForm" class="inline-flex h-8 items-center rounded-lg border border-slate-200 bg-white px-3 text-[11.5px] font-semibold text-slate-600 hover:bg-slate-50 cursor-pointer">Cancel</button>
          <button type="submit" :disabled="saving" class="inline-flex h-8 items-center rounded-lg bg-gradient-to-r from-blue-500 to-indigo-600 px-4 text-[11.5px] font-bold text-white shadow-md shadow-indigo-500/30 disabled:opacity-60 cursor-pointer">
            {{ saving ? "Saving..." : (isEditing ? "Update Product" : "Save Product") }}
          </button>
        </div>
      </div>
    </form>

    <div class="overflow-hidden rounded-xl border border-slate-200 bg-white shadow-sm">
      <div class="flex flex-col gap-2 border-b border-slate-200 bg-slate-50/70 px-3 py-2 lg:flex-row lg:items-center lg:justify-between">
        <div class="flex items-center gap-2">
          <p class="text-[12px] font-extrabold text-slate-800">Product List</p>
          <span class="rounded bg-slate-200/70 px-1.5 py-0.5 text-[10px] font-bold text-slate-600">{{ total.toLocaleString() }}</span>
          <span class="rounded bg-emerald-100 px-1.5 py-0.5 text-[10px] font-bold text-emerald-700">{{ activeOnPage }} Active</span>
        </div>
        <div class="flex flex-wrap items-center gap-2">
          <input v-model="search" type="search" placeholder="Search code or name..." class="h-7 w-52 rounded-[3px] border border-slate-300 bg-white px-2 text-[11px] outline-none focus:border-blue-700" />
          <select v-model="categoryFilter" class="h-7 rounded-[3px] border border-slate-300 bg-white px-2 text-[11px] outline-none focus:border-blue-700">
            <option value="">All categories</option>
            <option v-for="category in categories" :key="category.id" :value="category.id">{{ category.category_name }}</option>
          </select>
          <select v-model="statusFilter" class="h-7 rounded-[3px] border border-slate-300 bg-white px-2 text-[11px] outline-none focus:border-blue-700">
            <option value="all">All status</option>
            <option value="true">Active</option>
            <option value="false">Inactive</option>
          </select>
          <select v-model="serialFilter" class="h-7 rounded-[3px] border border-slate-300 bg-white px-2 text-[11px] outline-none focus:border-blue-700">
            <option value="all">All types</option>
            <option value="true">Serial product</option>
            <option value="false">Non serial</option>
          </select>
          <select v-model.number="pageSize" class="h-7 rounded-[3px] border border-slate-300 bg-white px-2 text-[11px] outline-none focus:border-blue-700">
            <option :value="25">25 / page</option>
            <option :value="50">50 / page</option>
            <option :value="100">100 / page</option>
          </select>
          <button type="button" @click="loadProducts" class="inline-flex h-6 items-center rounded border border-slate-300 bg-white px-2 text-[10px] font-semibold text-slate-600 hover:bg-slate-50 cursor-pointer">Refresh</button>
        </div>
      </div>

      <div class="overflow-x-auto">
        <table class="min-w-full border-collapse border border-slate-300 text-left text-[11px]">
          <thead>
            <tr class="bg-slate-100 text-[10px] font-bold uppercase text-slate-700">
              <th class="border border-slate-300 px-2 py-1">Image</th>
              <th class="border border-slate-300 px-2 py-1">Code</th>
              <th class="border border-slate-300 px-2 py-1">Product</th>
              <th class="border border-slate-300 px-2 py-1">Category</th>
              <th class="border border-slate-300 px-2 py-1">Unit</th>
              <th class="border border-slate-300 px-2 py-1 text-right">Purchase</th>
              <th class="border border-slate-300 px-2 py-1 text-right">Sale</th>
              <th class="border border-slate-300 px-2 py-1 text-right">Wholesale</th>
              <th class="border border-slate-300 px-2 py-1 text-right">Vat</th>
              <th class="border border-slate-300 px-2 py-1 text-right">Reorder</th>
              <th class="border border-slate-300 px-2 py-1">Type</th>
              <th class="border border-slate-300 px-2 py-1">Serial</th>
              <th class="border border-slate-300 px-2 py-1">Status</th>
              <th class="w-20 border border-slate-300 px-2 py-1 text-right">Action</th>
            </tr>
          </thead>
          <tbody>
            <tr v-if="loading"><td colspan="14" class="border border-slate-300 px-2 py-4 text-center text-slate-400">Loading products...</td></tr>
            <tr v-else-if="rows.length === 0"><td colspan="14" class="border border-slate-300 px-2 py-4 text-center text-slate-400">No products found.</td></tr>
            <tr v-for="row in rows" :key="row.id" class="hover:bg-blue-50/60" :class="editingId === row.id ? 'bg-amber-50/70' : 'bg-white'">
              <td class="border border-slate-300 px-2 py-[3px]">
                <img v-if="row.image_url" :src="row.image_url" alt="" class="h-8 w-8 rounded border border-slate-200 object-cover" />
                <span v-else class="text-slate-300">—</span>
              </td>
              <td class="border border-slate-300 px-2 py-[3px] font-bold text-slate-700">{{ row.product_code }}</td>
              <td class="border border-slate-300 px-2 py-[3px] font-semibold text-slate-900">{{ row.product_name }}</td>
              <td class="border border-slate-300 px-2 py-[3px] text-slate-600">{{ row.category_name || "-" }}</td>
              <td class="border border-slate-300 px-2 py-[3px] text-slate-600">{{ row.unit_name || "-" }}</td>
              <td class="border border-slate-300 px-2 py-[3px] text-right text-slate-700">{{ money(row.purchase_rate) }}</td>
              <td class="border border-slate-300 px-2 py-[3px] text-right font-semibold text-slate-800">{{ money(row.sale_rate) }}</td>
              <td class="border border-slate-300 px-2 py-[3px] text-right text-slate-700">{{ money(row.wholesale_rate) }}</td>
              <td class="border border-slate-300 px-2 py-[3px] text-right text-slate-600">{{ row.vat_percent }}%</td>
              <td class="border border-slate-300 px-2 py-[3px] text-right text-slate-600">{{ row.reorder_level }}</td>
              <td class="border border-slate-300 px-2 py-[3px]">
                <span class="rounded px-1.5 py-[1px] text-[9px] font-bold" :class="row.is_service ? 'bg-violet-100 text-violet-700' : 'bg-slate-100 text-slate-500'">
                  {{ row.is_service ? "Service" : "Product" }}
                </span>
              </td>
              <td class="border border-slate-300 px-2 py-[3px]">
                <span class="rounded px-1.5 py-[1px] text-[9px] font-bold" :class="row.is_serial ? 'bg-indigo-100 text-indigo-700' : 'bg-slate-100 text-slate-500'">
                  {{ row.is_serial ? "Serial" : "Non Serial" }}
                </span>
              </td>
              <td class="border border-slate-300 px-2 py-[3px]">
                <span class="rounded px-1.5 py-[1px] text-[9px] font-bold" :class="row.is_active ? 'bg-emerald-100 text-emerald-700' : 'bg-slate-100 text-slate-500'">
                  {{ row.is_active ? "Active" : "Inactive" }}
                </span>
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

      <div class="flex flex-col gap-2 border-t border-slate-200 bg-slate-50/70 px-3 py-2 sm:flex-row sm:items-center sm:justify-between">
        <p class="text-[10.5px] text-slate-500">
          Showing {{ showingFrom.toLocaleString() }}–{{ showingTo.toLocaleString() }} of {{ total.toLocaleString() }} products
        </p>
        <div class="flex items-center gap-1">
          <button type="button" :disabled="page <= 1 || loading" @click="goToPage(page - 1)" class="inline-flex h-6 items-center rounded border border-slate-300 bg-white px-2 text-[10px] font-semibold text-slate-600 disabled:opacity-40 cursor-pointer">Prev</button>
          <button
            v-for="number in pageNumbers"
            :key="number"
            type="button"
            @click="goToPage(number)"
            class="inline-flex h-6 w-6 items-center justify-center rounded border text-[10px] font-bold cursor-pointer"
            :class="number === page ? 'border-blue-600 bg-blue-600 text-white' : 'border-slate-300 bg-white text-slate-600 hover:bg-slate-50'"
          >
            {{ number }}
          </button>
          <button type="button" :disabled="page >= totalPages || loading" @click="goToPage(page + 1)" class="inline-flex h-6 items-center rounded border border-slate-300 bg-white px-2 text-[10px] font-semibold text-slate-600 disabled:opacity-40 cursor-pointer">Next</button>
        </div>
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
