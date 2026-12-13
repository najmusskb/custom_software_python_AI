<script setup>
import { computed, onBeforeUnmount, onMounted, ref } from "vue";
import { useRouter } from "vue-router";
import { useAppStore } from "@/stores/app";
import PosIcon from "@/components/PosIcon.vue";

const appStore = useAppStore();
const router = useRouter();

const ticker = [
  "Sales", "Purchase", "Accounts", "HR & Payroll", "Reports",
  "POS Billing", "Inventory", "Stock", "Customer Ledger", "Supplier",
  "Expense", "Bank", "Quotation", "Invoice", "Profit & Loss",
  "Salary", "Business Monitor", "Real-time ERP",
];

const now = ref(new Date());
let clockTimer = null;

onMounted(() => {
  clockTimer = setInterval(() => {
    now.value = new Date();
  }, 1000);
});

onBeforeUnmount(() => {
  if (clockTimer) clearInterval(clockTimer);
});

const clock = computed(() =>
  now.value.toLocaleTimeString("en-US", {
    hour: "2-digit",
    minute: "2-digit",
    second: "2-digit",
    hour12: true,
  })
);
</script>

<template>
  <header class="theme-invert sticky top-0 z-30 h-11 shrink-0 border-b border-blue-200 bg-gradient-to-r from-[#dbeafe] via-[#eff6ff] to-[#ede9fe] backdrop-blur">
    <div class="flex h-full items-center gap-2 px-3">
      <button
        type="button"
        class="lg:hidden inline-flex h-8 w-8 items-center justify-center rounded-md text-blue-700 hover:bg-blue-100 cursor-pointer"
        @click="appStore.toggleMobileSidebar"
        aria-label="Open menu"
      >
        <svg class="h-5 w-5" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M4 7h16M4 12h16M4 17h16"/></svg>
      </button>

      <div class="flex items-center gap-2.5 min-w-0 pr-2">
        <div class="hidden sm:inline-flex h-8 w-8 items-center justify-center overflow-hidden rounded-xl bg-gradient-to-br from-blue-600 via-indigo-600 to-violet-600 text-white shadow-md shadow-blue-300/50 ring-2 ring-white/70">
          <img v-if="appStore.logoUrl" :src="appStore.logoUrl" alt="logo" class="h-full w-full object-contain" />
          <span v-else class="text-[12px] font-black">{{ appStore.brandInitial }}</span>
        </div>
        <div class="min-w-0 leading-none">
          <p class="text-[15px] font-extrabold tracking-tight text-slate-900 truncate">{{ appStore.displayName }}</p>
          <p v-if="appStore.companyName && appStore.companyName !== appStore.displayName" class="hidden md:block text-[9px] font-bold tracking-[0.16em] text-blue-500 uppercase truncate">{{ appStore.companyName }}</p>
        </div>
      </div>

      <div class="hidden md:flex flex-1 min-w-0 items-center overflow-hidden px-2">
        <div class="relative flex w-full items-center overflow-hidden rounded-full border border-blue-200 bg-white/70 py-1 shadow-sm">
          <div class="flex w-max items-center topbar-marquee">
            <div v-for="g in 2" :key="g" class="flex items-center">
              <span
                v-for="(t, i) in ticker"
                :key="`${g}-${i}`"
                class="flex items-center gap-2 whitespace-nowrap px-3 text-[12px] font-extrabold tracking-tight text-indigo-700"
              >
                <span class="h-1.5 w-1.5 rounded-full bg-gradient-to-r from-blue-500 to-violet-500"></span>
                {{ t }}
              </span>
            </div>
          </div>
        </div>
      </div>

      <div class="ml-auto flex items-center gap-1.5 sm:gap-2">
        <button
          type="button"
          @click="appStore.toggleDarkMode"
          class="relative inline-flex h-8 w-[58px] shrink-0 items-center rounded-full border shadow-inner transition-colors duration-300 cursor-pointer"
          :class="appStore.darkMode ? 'bg-slate-800 border-slate-600' : 'bg-amber-100 border-amber-300'"
          :title="appStore.darkMode ? 'Switch to light mode' : 'Switch to dark mode'"
          :aria-label="appStore.darkMode ? 'Switch to light mode' : 'Switch to dark mode'"
        >
          <span class="pointer-events-none absolute left-1.5 inline-flex h-4 w-4 items-center justify-center text-amber-500 transition-opacity duration-300" :class="appStore.darkMode ? 'opacity-30' : 'opacity-100'">
            <svg class="h-4 w-4" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round">
              <circle cx="12" cy="12" r="4" />
              <path d="M12 2v2M12 20v2M2 12h2M20 12h2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M19.1 4.9l-1.4 1.4M6.3 17.7l-1.4 1.4" />
            </svg>
          </span>
          <span class="pointer-events-none absolute right-1.5 inline-flex h-4 w-4 items-center justify-center text-indigo-200 transition-opacity duration-300" :class="appStore.darkMode ? 'opacity-100' : 'opacity-30'">
            <svg class="h-4 w-4" viewBox="0 0 24 24" fill="currentColor">
              <path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z" />
            </svg>
          </span>
          <span
            class="relative z-10 inline-flex h-6 w-6 items-center justify-center rounded-full bg-white text-slate-700 shadow-md ring-1 ring-black/5 transition-transform duration-300"
            :class="appStore.darkMode ? 'translate-x-[30px]' : 'translate-x-[3px]'"
          >
            <svg v-if="appStore.darkMode" class="h-3.5 w-3.5" viewBox="0 0 24 24" fill="currentColor">
              <path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z" />
            </svg>
            <svg v-else class="h-3.5 w-3.5 text-amber-500" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round">
              <circle cx="12" cy="12" r="4" />
              <path d="M12 2v2M12 20v2M2 12h2M20 12h2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M19.1 4.9l-1.4 1.4M6.3 17.7l-1.4 1.4" />
            </svg>
          </span>
        </button>

        <div class="keep-dark hidden sm:flex items-center gap-1.5 rounded-lg border border-slate-700 bg-slate-900 px-2.5 py-1 shadow-inner ring-1 ring-white/10">
          <span class="h-1.5 w-1.5 rounded-full bg-emerald-400 animate-pulse"></span>
          <span class="font-mono text-[12px] font-bold tabular-nums tracking-wider text-emerald-300">{{ clock }}</span>
        </div>

        <div class="hidden lg:flex items-center gap-1.5 rounded-lg border border-emerald-200 bg-emerald-50 px-2.5 py-1.5 text-[11px] text-emerald-800 shadow-sm">
          <span class="h-2 w-2 rounded-full bg-emerald-500 animate-pulse"></span>
          <span class="font-bold max-w-[140px] truncate">{{ appStore.branchName }}</span>
        </div>

        <button
          @click="router.push('/sales/pos-sale')"
          class="hidden sm:inline-flex items-center gap-1.5 rounded-lg bg-gradient-to-r from-emerald-500 to-teal-600 px-3 py-1.5 text-[11px] font-extrabold text-white hover:from-emerald-600 hover:to-teal-700 transition-all cursor-pointer shadow-md shadow-emerald-200 ring-1 ring-white/30"
        >
          <PosIcon name="sales" :size="13" />
          <span>POS Sale</span>
        </button>

        <button class="relative inline-flex h-8 w-8 items-center justify-center rounded-lg border border-amber-200 bg-amber-50 text-amber-600 hover:bg-amber-100 hover:text-amber-700 cursor-pointer shadow-sm" title="Notifications">
          <svg class="h-[18px] w-[18px]" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M12 5a4 4 0 0 0-4 4v2.5l-1.5 2.5h11L16 11.5V9a4 4 0 0 0-4-4Z"/><path d="M9 17a3 3 0 0 0 6 0"/></svg>
          <span class="absolute right-1 top-1 h-2 w-2 rounded-full bg-rose-500 ring-2 ring-amber-50"></span>
        </button>

        <div class="flex items-center gap-2 pl-1 sm:pl-2 sm:border-l sm:border-blue-200">
          <div class="hidden md:block text-right leading-none">
            <p class="text-[11px] font-extrabold text-slate-800">{{ appStore.userName }}</p>
            <p class="text-[9px] font-bold text-blue-600 mt-0.5">Administrator</p>
          </div>
          <div class="inline-flex h-8 w-8 items-center justify-center rounded-full bg-gradient-to-br from-blue-600 via-indigo-600 to-violet-600 text-[10px] font-extrabold text-white ring-2 ring-blue-200 shadow-md shadow-blue-200">
            {{ appStore.userInitials }}
          </div>
        </div>
      </div>
    </div>
  </header>
</template>

<style scoped>
.topbar-marquee {
  animation: topbar-marquee 38s linear infinite;
}
@keyframes topbar-marquee {
  from { transform: translateX(0); }
  to { transform: translateX(-50%); }
}
.topbar-marquee:hover {
  animation-play-state: paused;
}
</style>
