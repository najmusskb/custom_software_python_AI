<script setup>
import { computed, onMounted, watch, watchEffect } from "vue";
import { useRoute } from "vue-router";
import { useAppStore } from "@/stores/app";
import { useAuthStore } from "@/stores/auth";
import Sidebar from "@/components/Sidebar.vue";
import TopBar from "@/components/TopBar.vue";

const appStore = useAppStore();
const auth = useAuthStore();
const route = useRoute();

const isPublic = computed(() => !!route.meta.public);

function hydrate() {
  appStore.initTheme();
  appStore.loadBranding();
  if (auth.isLoggedIn) appStore.loadBranches();
}

onMounted(hydrate);
watch(() => auth.isLoggedIn, (v) => { if (v) appStore.loadBranches(); });

const pageTitle = computed(() => route.meta.title || "Dashboard");
const moduleName = computed(() => route.meta.module || "Workspace");

watchEffect(() => {
  const brand = appStore.displayName;
  const page = pageTitle.value;
  document.title =
    page && page !== "Dashboard"
      ? `${page} · ${brand}`
      : `${brand} · Retail & POS Software`;
});

const today = new Intl.DateTimeFormat("en-GB", {
  weekday: "short",
  day: "2-digit",
  month: "short",
  year: "numeric",
}).format(new Date());
</script>

<template>
  <RouterView v-if="isPublic" v-slot="{ Component, route: r }">
    <component :is="Component" :key="r.fullPath" />
  </RouterView>

  <div v-else class="app-root min-h-screen bg-gradient-to-br from-[#eef4ff] via-[#f7faff] to-[#f3f0ff] text-slate-700">
    <TopBar />

    <div class="flex min-w-0">
      <Sidebar />

      <div class="theme-invert flex-1 min-w-0 flex flex-col">
        <!-- Breadcrumb / context bar -->
        <div class="sticky top-11 z-20 border-b border-blue-100 bg-white/85 backdrop-blur px-3 sm:px-4 py-2 shadow-[0_1px_0_rgba(147,197,253,0.35)]">
          <div class="flex flex-wrap items-center justify-between gap-2">
            <div class="flex items-center gap-2 min-w-0 text-[12px]">
              <span class="inline-flex items-center gap-1.5 rounded-full border border-emerald-200 bg-emerald-50 px-2 py-0.5 text-emerald-700">
                <span class="h-1.5 w-1.5 rounded-full bg-emerald-500"></span>
                <span class="hidden sm:inline font-bold">Workspace</span>
              </span>
              <svg class="h-3.5 w-3.5 text-blue-300" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="m9 6 6 6-6 6"/></svg>
              <span class="inline-flex items-center rounded-full border border-blue-200 bg-blue-50 px-2 py-0.5 font-bold text-blue-700 truncate">{{ moduleName }}</span>
              <svg class="h-3.5 w-3.5 text-blue-300" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="m9 6 6 6-6 6"/></svg>
              <span class="font-extrabold text-slate-800 truncate">{{ pageTitle }}</span>
            </div>
            <div class="flex items-center gap-2 text-[11px] text-slate-500">
              <span class="hidden sm:inline-flex items-center rounded-md border border-violet-200 bg-violet-50 px-2 py-0.5 font-semibold text-violet-700">{{ today }}</span>
              <span class="hidden md:inline text-slate-300">|</span>
              <span class="hidden md:inline">Branch: <span class="font-bold text-blue-700">{{ appStore.branchName }}</span></span>
            </div>
          </div>
        </div>

        <main class="flex-1 min-w-0 p-3 sm:p-4">
          <RouterView />
        </main>

        <footer class="border-t border-blue-100 bg-white/90 px-4 py-2.5">
          <div class="flex flex-wrap items-center justify-between gap-2 text-[11px] text-slate-500">
            <div class="flex items-center gap-3">
              <span class="font-extrabold text-slate-800">{{ appStore.displayName }}</span>
            </div>
            <div class="flex items-center gap-3">
              <span class="inline-flex items-center gap-1.5 rounded-full border border-emerald-200 bg-emerald-50 px-2 py-0.5">
                <span class="h-1.5 w-1.5 rounded-full bg-emerald-500"></span>
                <span class="text-emerald-700 font-bold">System Ready</span>
              </span>
              <span class="text-blue-200">|</span>
              <span class="font-semibold text-slate-600">v1.0.0</span>
            </div>
          </div>
        </footer>
      </div>
    </div>
  </div>
</template>
