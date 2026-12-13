<script setup>
import { computed, onMounted, reactive, ref } from "vue";
import PosIcon from "@/components/PosIcon.vue";
import { fetchCompanyProfile, saveCompanyProfile } from "@/services/api";
import { useAppStore } from "@/stores/app";

const appStore = useAppStore();

const companyTypes = [
  { value: "sole", label: "Sole Proprietorship" },
  { value: "partnership", label: "Partnership" },
  { value: "llc", label: "Limited Liability Company (LLC)" },
  { value: "private", label: "Private Limited Company" },
  { value: "public", label: "Public Limited Company" },
  { value: "coop", label: "Co-operative" },
  { value: "other", label: "Other" },
];

const emptyForm = () => ({
  company_name: "",
  legal_name: "",
  brand_name: "",
  company_type: "sole",
  industry: "",
  tagline: "",
  about: "",
  incorporation_date: "",
  trade_license_no: "",
  trade_license_expiry: "",
  registration_no: "",
  tin_number: "",
  bin_number: "",
  vat_registration_no: "",
  tax_office: "",
  phone: "",
  mobile: "",
  alt_phone: "",
  email: "",
  support_email: "",
  website: "",
  address_line1: "",
  address_line2: "",
  city: "",
  area: "",
  district: "",
  postal_code: "",
  country: "Bangladesh",
  google_map_url: "",
  currency_code: "BDT",
  currency_symbol: "৳",
  fiscal_year_start: "07-01",
  default_tax_rate: 0,
  bank_name: "",
  bank_account_name: "",
  bank_account_no: "",
  bank_branch: "",
  bank_routing_no: "",
  bank_swift: "",
  invoice_prefix: "INV",
  invoice_footer: "",
  terms_and_conditions: "",
  is_active: true,
});

const form = reactive(emptyForm());
const logoFile = ref(null);
const logoPreview = ref("");
const existingLogo = ref("");
const loading = ref(true);
const saving = ref(false);
const error = ref("");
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
  toastTimer = setTimeout(() => {
    toast.show = false;
  }, 3600);
}

function hideToast() {
  toast.show = false;
  if (toastTimer) clearTimeout(toastTimer);
}

const fields = [
  { key: "company_name", label: "Company Name", required: true, span: 2, placeholder: "Sakib Retail Ltd." },
  { key: "legal_name", label: "Legal Name", placeholder: "Registered name" },
  { key: "brand_name", label: "Brand Name", placeholder: "SakibPos" },
  { key: "company_type", label: "Company Type", type: "select" },
  { key: "industry", label: "Industry", placeholder: "Retail, Wholesale, FMCG..." },
  { key: "tagline", label: "Tagline", placeholder: "Your trusted retail partner" },
  { key: "about", label: "About", type: "textarea", span: 2, placeholder: "Short description of the business..." },

  { key: "incorporation_date", label: "Incorporation", type: "date" },
  { key: "trade_license_no", label: "Trade License", placeholder: "TRAD-000000" },
  { key: "trade_license_expiry", label: "License Expiry", type: "date" },
  { key: "registration_no", label: "RJSC No.", placeholder: "Company reg. no." },
  { key: "tin_number", label: "TIN Number", placeholder: "Tax Identification No." },
  { key: "bin_number", label: "BIN Number", placeholder: "Business ID No." },
  { key: "vat_registration_no", label: "VAT No.", placeholder: "VAT registration no." },
  { key: "tax_office", label: "Tax Office", placeholder: "Tax circle / zone" },

  { key: "phone", label: "Phone", type: "tel", placeholder: "+880 1XXX-XXXXXX" },
  { key: "mobile", label: "Mobile", type: "tel", placeholder: "+880 1XXX-XXXXXX" },
  { key: "alt_phone", label: "Alt. Phone", type: "tel", placeholder: "Optional" },
  { key: "email", label: "Email", type: "email", placeholder: "info@company.com" },
  { key: "support_email", label: "Support Email", type: "email", placeholder: "support@company.com" },
  { key: "website", label: "Website", type: "url", placeholder: "https://company.com" },

  { key: "address_line1", label: "Address 1", span: 2, placeholder: "House / Road / Block" },
  { key: "address_line2", label: "Address 2", placeholder: "Additional address" },
  { key: "city", label: "City", placeholder: "Dhaka" },
  { key: "area", label: "Area / Thana", placeholder: "Gulshan" },
  { key: "district", label: "District", placeholder: "Dhaka" },
  { key: "postal_code", label: "Postal Code", placeholder: "1212" },
  { key: "country", label: "Country", placeholder: "Bangladesh" },
  { key: "google_map_url", label: "Map Link", type: "url", placeholder: "https://maps.google.com/..." },

  { key: "currency_code", label: "Currency Code", placeholder: "BDT" },
  { key: "currency_symbol", label: "Currency Symbol", placeholder: "৳" },
  { key: "fiscal_year_start", label: "Fiscal Start", placeholder: "MM-DD", hint: "07-01 = 1 July" },
  { key: "default_tax_rate", label: "Tax / VAT %", type: "number", placeholder: "0.00" },
  { key: "bank_name", label: "Bank Name", placeholder: "Bank name" },
  { key: "bank_account_name", label: "Account Name", placeholder: "Account holder" },
  { key: "bank_account_no", label: "Account No.", placeholder: "Bank account number" },
  { key: "bank_branch", label: "Branch", placeholder: "Branch name" },
  { key: "bank_routing_no", label: "Routing No.", placeholder: "Routing no." },
  { key: "bank_swift", label: "SWIFT / BIC", placeholder: "SWIFT code" },

  { key: "invoice_prefix", label: "Invoice Prefix", placeholder: "INV" },
  { key: "invoice_footer", label: "Invoice Footer", span: 2, placeholder: "Thank you for your business!" },
  { key: "terms_and_conditions", label: "Terms", type: "textarea", span: 2, placeholder: "Payment terms, return policy, warranty..." },
];

const inputBase =
  "h-7 w-full rounded-[3px] border border-slate-400 bg-white px-2 text-[12px] text-slate-900 placeholder:text-slate-400 outline-none transition-colors focus:border-blue-700 focus:ring-1 focus:ring-blue-300";
const textareaBase =
  "w-full rounded-[3px] border border-slate-400 bg-white px-2 py-1 text-[12px] leading-snug text-slate-900 placeholder:text-slate-400 outline-none transition-colors focus:border-blue-700 focus:ring-1 focus:ring-blue-300 resize-y";

const dateKeys = new Set(
  fields.filter((field) => field.type === "date").map((field) => field.key)
);

const initials = computed(() => {
  const name = (form.company_name || "Company").trim();
  return (
    name
      .split(" ")
      .filter(Boolean)
      .slice(0, 2)
      .map((part) => part[0]?.toUpperCase())
      .join("") || "CP"
  );
});

const companyTypeLabel = computed(
  () => companyTypes.find((type) => type.value === form.company_type)?.label || "—"
);

const isSuccess = computed(() => toast.type === "success");

const barcode = [1, 2, 1, 1, 3, 1, 2, 1, 1, 2, 3, 1, 1, 2, 1, 3, 1, 2, 2, 1, 3, 1, 2, 1, 1, 3, 1, 2];

async function load() {
  loading.value = true;
  error.value = "";
  try {
    const data = await fetchCompanyProfile();
    Object.keys(form).forEach((key) => {
      if (key in data && data[key] !== null && data[key] !== undefined) {
        form[key] = data[key];
      }
    });
    existingLogo.value = data.logo_url || "";
    logoPreview.value = data.logo_url || "";
  } catch (e) {
    error.value = "Company profile load korte parlam na. Backend server cholche kina check koro.";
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

async function save() {
  error.value = "";
  if (!form.company_name.trim()) {
    showToast("error", "Missing field", "Company name required.");
    return;
  }
  saving.value = true;
  try {
    const payload = new FormData();
    Object.entries(form).forEach(([key, value]) => {
      if (dateKeys.has(key)) {
        if (value) payload.append(key, value);
        return;
      }
      if (key === "default_tax_rate") {
        payload.append(key, value === "" ? "0" : value);
        return;
      }
      if (key === "is_active") {
        payload.append(key, value ? "true" : "false");
        return;
      }
      payload.append(key, value ?? "");
    });
    if (logoFile.value) payload.append("logo", logoFile.value);

    const data = await saveCompanyProfile(payload);
    existingLogo.value = data.logo_url || existingLogo.value;
    logoPreview.value = existingLogo.value;
    logoFile.value = null;

    appStore.setBranding(data);

    showToast("success", "Saved successfully", "Company profile updated.");
  } catch (e) {
    const detail = e?.response?.data;
    showToast(
      "error",
      "Save failed",
      detail
        ? typeof detail === "string"
          ? detail
          : "Please check the submitted values."
        : "Backend connection check koro."
    );
  } finally {
    saving.value = false;
  }
}

onMounted(load);
</script>

<template>
  <div class="space-y-3">
    <!-- Toolbar -->
    <div class="flex flex-col gap-2 rounded-xl border border-slate-200 bg-white/80 px-3.5 py-2 shadow-sm backdrop-blur sm:flex-row sm:items-center sm:justify-between">
      <div class="flex items-center gap-2.5 min-w-0">
        <span class="inline-flex h-9 w-9 shrink-0 items-center justify-center rounded-lg bg-gradient-to-br from-blue-500 to-indigo-600 text-white shadow-md shadow-indigo-500/30">
          <PosIcon name="administration" :size="17" />
        </span>
        <div class="min-w-0 leading-tight">
          <p class="truncate text-[14px] font-extrabold tracking-tight text-slate-900">Company Profile</p>
          <p class="truncate text-[10.5px] text-slate-400">Administration · Business identity, legal, contact &amp; banking</p>
        </div>
      </div>
      <div class="flex items-center gap-2 shrink-0">
        <span class="hidden items-center gap-1 rounded-full bg-emerald-50 px-2 py-0.5 text-[10px] font-bold text-emerald-700 ring-1 ring-emerald-200 sm:inline-flex">
          <span class="h-1.5 w-1.5 rounded-full bg-emerald-500 animate-pulse"></span> Active
        </span>
        <button
          type="button"
          @click="load"
          class="inline-flex h-8 items-center gap-1.5 rounded-lg border border-slate-200 bg-white px-3 text-[11.5px] font-semibold text-slate-700 transition-all hover:bg-slate-50 cursor-pointer"
        >
          <svg class="h-3.5 w-3.5 text-slate-500" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M20 11a8 8 0 1 0-2.3 5.7M20 4v7h-7"/></svg>
          Reload
        </button>
        <button
          type="button"
          @click="save"
          :disabled="saving"
          class="inline-flex h-8 items-center gap-1.5 rounded-lg bg-gradient-to-r from-blue-500 to-indigo-600 px-3.5 text-[11.5px] font-bold text-white shadow-md shadow-indigo-500/30 transition-all hover:from-blue-600 hover:to-indigo-700 disabled:opacity-60 disabled:cursor-not-allowed cursor-pointer"
        >
          <svg v-if="!saving" class="h-3.5 w-3.5" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><path d="M5 12l5 5L20 7"/></svg>
          <svg v-else class="h-3.5 w-3.5 animate-spin" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 3a9 9 0 1 0 9 9" stroke-linecap="round"/></svg>
          {{ saving ? "Saving..." : "Save" }}
        </button>
      </div>
    </div>

    <!-- Alerts -->
    <div v-if="error" class="flex items-start gap-2 rounded-xl border border-rose-200 bg-rose-50 px-3.5 py-2 text-[11.5px] font-semibold text-rose-700">
      <svg class="mt-0.5 h-4 w-4 shrink-0" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><circle cx="12" cy="12" r="9"/><path d="M12 8v5M12 16h.01"/></svg>
      <span class="break-all">{{ error }}</span>
    </div>

    <!-- Single form -->
    <form
      class="relative rounded-xl border border-slate-200 bg-white/85 p-4 shadow-sm backdrop-blur"
      @submit.prevent="save"
    >
      <div class="pointer-events-none absolute inset-x-0 top-0 h-1 rounded-t-xl bg-blue-600"></div>

      <div v-if="loading" class="py-12 text-center">
        <svg class="mx-auto h-6 w-6 animate-spin text-indigo-500" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 3a9 9 0 1 0 9 9" stroke-linecap="round"/></svg>
        <p class="mt-2 text-[12px] font-semibold text-slate-500">Loading company profile...</p>
      </div>

      <template v-else>
        <!-- Logo strip -->
        <div class="flex flex-wrap items-center gap-3 border-b border-slate-100 pb-3">
          <div class="flex h-11 w-11 shrink-0 items-center justify-center overflow-hidden rounded-xl border border-slate-200 bg-gradient-to-br from-slate-50 to-slate-100 shadow-inner">
            <img v-if="logoPreview" :src="logoPreview" alt="Company logo" class="h-full w-full object-contain" />
            <span v-else class="text-sm font-extrabold text-slate-400">{{ initials }}</span>
          </div>
          <div class="min-w-0">
            <p class="truncate text-[13px] font-extrabold text-slate-800">{{ form.company_name || "Company Name" }}</p>
            <p class="truncate text-[10.5px] text-slate-400">{{ form.tagline || companyTypeLabel }}</p>
          </div>
          <div class="ml-auto flex items-center gap-2">
            <label class="inline-flex h-8 items-center gap-1.5 rounded-lg border border-slate-200 bg-white px-3 text-[11px] font-bold text-slate-700 transition-all hover:bg-slate-50 cursor-pointer">
              <svg class="h-3.5 w-3.5 text-slate-500" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M12 16V4m0 0 4 4m-4-4-4 4M4 16v3h16v-3"/></svg>
              {{ logoPreview ? "Change Logo" : "Upload Logo" }}
              <input type="file" accept="image/*" class="hidden" @change="onLogoChange" />
            </label>
            <button
              v-if="logoFile"
              type="button"
              @click="cancelLogo"
              class="inline-flex h-8 items-center rounded-lg px-2 text-[11px] font-semibold text-slate-500 hover:bg-slate-100 cursor-pointer"
            >
              Cancel
            </button>
          </div>
        </div>

        <!-- Dense field grid -->
        <div class="mt-3 grid grid-cols-1 gap-x-5 gap-y-1.5 md:grid-cols-2 xl:grid-cols-3">
          <div
            v-for="field in fields"
            :key="field.key"
            class="flex items-center gap-2"
            :class="field.span === 2 ? 'md:col-span-2 xl:col-span-3' : ''"
          >
            <label
              :for="`cf-${field.key}`"
              class="w-[84px] shrink-0 text-right text-[10.5px] font-bold leading-tight text-blue-800"
            >
              {{ field.label }}
              <span v-if="field.required" class="text-rose-500">*</span>
            </label>

            <textarea
              v-if="field.type === 'textarea'"
              :id="`cf-${field.key}`"
              v-model="form[field.key]"
              rows="2"
              :placeholder="field.placeholder"
              :class="textareaBase"
            ></textarea>

            <select
              v-else-if="field.type === 'select'"
              :id="`cf-${field.key}`"
              v-model="form[field.key]"
              :class="inputBase"
            >
              <option v-for="option in companyTypes" :key="option.value" :value="option.value">{{ option.label }}</option>
            </select>

            <input
              v-else
              :id="`cf-${field.key}`"
              :type="field.type || 'text'"
              v-model="form[field.key]"
              :placeholder="field.placeholder"
              :step="field.type === 'number' ? '0.01' : undefined"
              :class="inputBase"
            />
          </div>
        </div>

        <p class="mt-2 pl-[92px] text-[10px] text-slate-400">Fiscal Start format MM-DD (07-01 = 1 July)</p>

        <div class="mt-3 flex items-center justify-between border-t border-slate-100 pt-3">
          <p class="text-[10.5px] text-slate-400">All information auto invoice header &amp; receipt branding e use hobe.</p>
          <button
            type="submit"
            :disabled="saving"
            class="inline-flex h-8 items-center gap-1.5 rounded-lg bg-gradient-to-r from-blue-500 to-indigo-600 px-4 text-[11.5px] font-bold text-white shadow-md shadow-indigo-500/30 transition-all hover:from-blue-600 hover:to-indigo-700 disabled:opacity-60 disabled:cursor-not-allowed cursor-pointer"
          >
            <svg v-if="!saving" class="h-3.5 w-3.5" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><path d="M5 12l5 5L20 7"/></svg>
            {{ saving ? "Saving..." : "Save Profile" }}
          </button>
        </div>
      </template>
    </form>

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
                <p class="truncate text-center text-[7.5px] font-black uppercase tracking-[0.34em] text-slate-400">{{ appStore.displayName }} · System</p>

                <div class="mt-2 flex items-center justify-center gap-1.5">
                  <span
                    class="flex h-5 w-5 shrink-0 items-center justify-center rounded-full text-white"
                    :class="isSuccess ? 'bg-emerald-500' : 'bg-rose-500'"
                  >
                    <svg v-if="isSuccess" class="h-3 w-3" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3"><path d="M5 12.5l4.5 4.5L19 7.5" stroke-linecap="round" stroke-linejoin="round"/></svg>
                    <svg v-else class="h-3 w-3" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6"><path d="M12 8v5M12 16.5h.01" stroke-linecap="round"/></svg>
                  </span>
                  <p class="text-[14px] font-extrabold tracking-tight text-slate-900">{{ toast.title }}</p>
                </div>
                <p class="mt-0.5 text-center text-[10px] leading-snug text-slate-500">{{ toast.message }}</p>

                <div class="my-2.5 border-t border-dashed border-slate-300"></div>

                <div class="space-y-1 font-mono text-[9px] uppercase tracking-[0.12em]">
                  <div class="flex items-center justify-between">
                    <span class="text-slate-400">Status</span>
                    <span class="font-bold" :class="isSuccess ? 'text-emerald-600' : 'text-rose-600'">{{ isSuccess ? "Confirmed" : "Failed" }}</span>
                  </div>
                  <div class="flex items-center justify-between">
                    <span class="text-slate-400">Time</span>
                    <span class="font-bold text-slate-700">{{ toast.time }}</span>
                  </div>
                  <div class="flex items-center justify-between">
                    <span class="text-slate-400">Ref</span>
                    <span class="font-bold text-slate-700">#{{ toast.ref }}</span>
                  </div>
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
.receipt-shadow {
  filter: drop-shadow(0 16px 24px rgba(2, 6, 23, 0.28));
}

.receipt-mask {
  --r: 8px;
  -webkit-mask:
    linear-gradient(#000 0 0) top / 100% calc(100% - var(--r)) no-repeat,
    conic-gradient(from -45deg at bottom, #0000, #000 1deg 89deg, #0000 90deg) bottom / calc(2 * var(--r)) var(--r)
      repeat-x;
  mask:
    linear-gradient(#000 0 0) top / 100% calc(100% - var(--r)) no-repeat,
    conic-gradient(from -45deg at bottom, #0000, #000 1deg 89deg, #0000 90deg) bottom / calc(2 * var(--r)) var(--r)
      repeat-x;
}

.receipt-paper {
  clip-path: inset(0 0 100% 0);
  animation: printOut 0.85s cubic-bezier(0.22, 0.9, 0.3, 1) forwards;
}

.receipt-enter-active {
  transition: opacity 0.25s ease, transform 0.5s cubic-bezier(0.34, 1.4, 0.64, 1);
}
.receipt-enter-from {
  opacity: 0;
  transform: translateY(-10px) scale(0.97);
}
.receipt-leave-active {
  transition: opacity 0.3s ease, transform 0.35s ease;
}
.receipt-leave-to {
  opacity: 0;
  transform: translateY(-8px) scale(0.98);
}

@keyframes printOut {
  from {
    clip-path: inset(0 0 100% 0);
  }
  to {
    clip-path: inset(0 0 0 0);
  }
}
</style>
