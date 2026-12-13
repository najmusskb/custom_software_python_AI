<script setup>
import { computed, ref, watch } from "vue";
import { useRoute } from "vue-router";
import { useAppStore } from "@/stores/app";
import PosIcon from "@/components/PosIcon.vue";
import { navGroups } from "@/data/navigation.js";

const appStore = useAppStore();
const route = useRoute();

const quickLinks = [
  { label: "POS", to: "/sales/pos-sale", icon: "sales", cls: "text-white bg-gradient-to-br from-emerald-500 to-teal-600 border-emerald-400/50 shadow-sm shadow-emerald-200 hover:from-emerald-600 hover:to-teal-700" },
  { label: "Purchase", to: "/purchase/entry", icon: "purchase", cls: "text-white bg-gradient-to-br from-sky-500 to-blue-600 border-sky-400/50 shadow-sm shadow-sky-200 hover:from-sky-600 hover:to-blue-700" },
  { label: "Cash", to: "/accounts/cash-view", icon: "accounts", cls: "text-white bg-gradient-to-br from-violet-500 to-purple-600 border-violet-400/50 shadow-sm shadow-violet-200 hover:from-violet-600 hover:to-purple-700" },
  { label: "Expense", to: "/accounts/expense-income-entry", icon: "billing", cls: "text-white bg-gradient-to-br from-amber-400 to-orange-500 border-amber-400/50 shadow-sm shadow-amber-200 hover:from-amber-500 hover:to-orange-600" },
  { label: "Reports", to: "/reports/profit-loss", icon: "reports", cls: "text-white bg-gradient-to-br from-rose-500 to-pink-600 border-rose-400/50 shadow-sm shadow-rose-200 hover:from-rose-600 hover:to-pink-700" },
];

const expanded = ref({});
const todayLabel = new Intl.DateTimeFormat("en-US", { weekday: "short", day: "2-digit", month: "short", year: "numeric" }).format(new Date());

function isActive(path) {
  if (path === "/") return route.path === "/";
  return route.path === path;
}
function groupHasActive(group) {
  if (route.path === `/module/${group.id}`) return true;
  return group.items.some((it) => isActive(it.to));
}
function syncExpanded() {
  const next = { ...expanded.value };
  for (const g of navGroups) {
    if (g.id === "dashboard" || g.id === "monitor") { next[g.id] = false; continue; }
    if (groupHasActive(g)) next[g.id] = true;
    if (next[g.id] === undefined) next[g.id] = g.id === "sales";
  }
  expanded.value = next;
}
watch(() => route.path, syncExpanded, { immediate: true });
function toggleGroup(id) { expanded.value = { ...expanded.value, [id]: !expanded.value[id] }; }
function handleGroupClick(group) {
  if (appStore.sidebarCollapsed) {
    appStore.sidebarCollapsed = false;
    expanded.value = { ...expanded.value, [group.id]: true };
    return;
  }
  toggleGroup(group.id);
}
function handleLogout() {
  try {
    ["token", "access", "refresh", "auth_token", "user"].forEach((k) => localStorage.removeItem(k));
  } catch {}
  window.location.href = "/";
}
const singleLinkGroups = computed(() => new Set(["dashboard", "monitor"]));
</script>
<template>
  <div
    v-if="appStore.mobileSidebarOpen"
    class="fixed inset-0 z-40 bg-slate-900/25 lg:hidden"
    @click="appStore.closeMobileSidebar"
  />

  <aside
    :class="[
      'theme-invert fixed inset-y-0 left-0 z-50 flex flex-col bg-[#dbeafe] border-r border-[#93c5fd] transition-[width,transform] duration-200 lg:sticky lg:top-11 lg:h-[calc(100vh-44px)] select-none',
      appStore.sidebarCollapsed ? 'lg:w-[68px]' : 'lg:w-[278px]',
      appStore.mobileSidebarOpen ? 'translate-x-0 w-[286px] shadow-xl' : '-translate-x-full lg:translate-x-0',
    ]"
  >
    <div class="h-[3px] w-full bg-gradient-to-r from-emerald-500 via-sky-500 via-40% to-rose-500 shrink-0"></div>

    <div class="flex h-10 items-center justify-between px-1.5 border-b border-[#93c5fd] bg-[#dbeafe]">
      <div v-if="!appStore.sidebarCollapsed" class="flex items-center gap-1.5 min-w-0">
        <span class="inline-flex h-7 w-7 items-center justify-center rounded-lg bg-gradient-to-br from-blue-600 to-indigo-700 text-white shadow-md shadow-blue-300/50 ring-1 ring-white/40">
          <PosIcon name="dashboard" :size="14" />
        </span>
      </div>
      <button
        type="button"
        class="hidden lg:inline-flex h-7 w-7 items-center justify-center rounded-md border border-[#93c5fd] bg-white/60 text-slate-700 hover:bg-[#1e40af] hover:text-white hover:border-[#1e40af] transition-colors cursor-pointer"
        :class="appStore.sidebarCollapsed ? 'mx-auto' : 'ml-auto'"
        :title="appStore.sidebarCollapsed ? 'Expand sidebar' : 'Collapse sidebar'"
        @click="appStore.toggleSidebar"
      >
        <PosIcon :name="appStore.sidebarCollapsed ? 'chevrons-right' : 'chevrons-left'" :size="14" />
      </button>
      <button
        type="button"
        class="lg:hidden inline-flex h-7 w-7 items-center justify-center rounded-md border border-[#93c5fd] bg-white/60 text-slate-600 hover:bg-white cursor-pointer ml-auto"
        @click="appStore.closeMobileSidebar"
      >
        <svg class="h-4 w-4" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M6 6l12 12M18 6 6 18"/></svg>
      </button>
    </div>

    <div class="border-b border-[#93c5fd] bg-[#dbeafe] px-1 py-1">
      <div :class="appStore.sidebarCollapsed ? 'flex flex-col items-center gap-1' : 'grid grid-cols-5 gap-1'">
        <RouterLink
          v-for="q in quickLinks"
          :key="q.to"
          :to="q.to"
          :title="q.label"
          @click="appStore.closeMobileSidebar"
          class="inline-flex items-center justify-center rounded-lg border transition-all duration-150 hover:-translate-y-px"
          :class="[q.cls, appStore.sidebarCollapsed ? 'h-9 w-9' : 'h-8 w-full']"
        >
          <PosIcon :name="q.icon" :size="15" />
        </RouterLink>
      </div>
    </div>

    <nav class="flex-1 min-h-0 overflow-y-auto px-1 py-1 space-y-0 bg-[#dbeafe]" aria-label="Main Navigation">
      <div v-for="group in navGroups" :key="group.id" class="mb-0">
        <RouterLink
          v-if="singleLinkGroups.has(group.id)"
          :to="group.items[0].to"
          @click="appStore.closeMobileSidebar"
          :title="group.title"
          :class="[
            'group relative flex items-center gap-1.5 px-1.5 py-[6px] text-[13px] font-bold transition-all duration-150 border border-b-0 last:border-b',
            appStore.sidebarCollapsed ? 'justify-center px-0' : '',
            isActive(group.items[0].to) ? group.accent.rowActive : [group.accent.row, group.accent.rowHover],
          ]"
        >
          <span :class="['inline-flex h-7 w-7 shrink-0 items-center justify-center rounded-lg transition-all duration-150', isActive(group.items[0].to) ? group.accent.icon : group.accent.iconIdle]">
            <PosIcon :name="group.icon" :size="15" />
          </span>
          <span v-if="!appStore.sidebarCollapsed" class="truncate">{{ group.title }}</span>
        </RouterLink>

        <template v-else>
          <button
            type="button"
            @click="handleGroupClick(group)"
            :title="group.title"
            :class="[
              'w-full group relative flex items-center gap-1.5 px-1.5 py-[6px] text-[13px] font-bold transition-all duration-150 cursor-pointer border border-b-0',
              appStore.sidebarCollapsed ? 'justify-center px-0' : '',
              groupHasActive(group) ? group.accent.rowActive : [group.accent.row, group.accent.rowHover],
            ]"
          >
            <span :class="['inline-flex h-7 w-7 shrink-0 items-center justify-center rounded-lg transition-all duration-150', groupHasActive(group) ? group.accent.icon : group.accent.iconIdle]">
              <PosIcon :name="group.icon" :size="15" />
            </span>
            <span v-if="!appStore.sidebarCollapsed" class="flex-1 text-left truncate">{{ group.title }}</span>
            <span v-if="!appStore.sidebarCollapsed" class="ml-auto inline-flex items-center gap-1">
              <span class="text-[9px] font-bold tabular-nums rounded-md border px-1.5 py-0.5 leading-none shadow-sm" :class="group.accent.count">{{ group.items.length }}</span>
              <svg :class="['h-3.5 w-3.5 text-slate-600 transition-transform duration-200', expanded[group.id] ? 'rotate-90' : '']" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8">
                <path d="m9 6 6 6-6 6" />
              </svg>
            </span>
          </button>

          <div
            v-if="!appStore.sidebarCollapsed && expanded[group.id]"
            class="border-l border-r border-b bg-[#eff6ff]"
            :class="group.accent.rail"
          >
            <div class="ml-2 pl-1.5 py-0.5 border-l-2 space-y-0" :class="group.accent.rail">
              <RouterLink
                v-for="item in group.items"
                :key="item.to"
                :to="item.to"
                @click="appStore.closeMobileSidebar"
                :class="[
                  'group flex items-center gap-1.5 px-1.5 py-[4px] text-[12px] font-semibold transition-all duration-150 border-y border-transparent rounded-sm',
                  isActive(item.to)
                    ? [group.accent.subActive, 'border-y-current/10']
                    : [group.accent.sub, group.accent.subHover],
                ]"
              >
                <span :class="['inline-flex h-5 w-5 shrink-0 items-center justify-center rounded border transition-colors', isActive(item.to) ? group.accent.subIconActive : group.accent.subIcon]">
                  <PosIcon :name="item.icon" :size="11" />
                </span>
                <span class="truncate leading-tight">{{ item.label }}</span>
              </RouterLink>
            </div>
          </div>
          <div v-else-if="!appStore.sidebarCollapsed" class="border-b" :class="group.accent.rail"></div>
        </template>
      </div>
    </nav>

    <div class="shrink-0 border-t border-[#93c5fd] bg-[#dbeafe] p-1">
      <div v-if="!appStore.sidebarCollapsed" class="rounded-xl border border-[#93c5fd] bg-gradient-to-br from-[#eff6ff] via-white to-[#dbeafe] p-1.5 shadow-sm">
        <div class="flex items-center gap-2 px-0.5">
          <div class="inline-flex h-9 w-9 shrink-0 items-center justify-center rounded-xl bg-gradient-to-br from-blue-600 to-indigo-700 text-white text-[11px] font-extrabold shadow-md shadow-blue-300/50 ring-2 ring-white">
            {{ appStore.userInitials }}
          </div>
          <div class="min-w-0 flex-1">
            <p class="text-[12px] font-extrabold text-slate-900 truncate leading-tight">{{ appStore.userName }}</p>
          </div>
          <span class="inline-flex items-center gap-1 rounded-full border border-emerald-300 bg-emerald-50 px-1.5 py-0.5 text-[9px] font-bold text-emerald-700">
            <span class="h-1.5 w-1.5 rounded-full bg-emerald-500 animate-pulse"></span>Online
          </span>
        </div>

        <div class="mt-1.5 grid grid-cols-2 gap-1">
          <div class="flex items-center gap-1.5 rounded-lg border border-[#bfdbfe] bg-white/80 px-2 py-1">
            <span class="inline-flex h-5 w-5 items-center justify-center rounded-md bg-sky-100 text-sky-700 border border-sky-200">
              <PosIcon name="monitor" :size="11" />
            </span>
            <div class="min-w-0">
              <p class="text-[8px] font-bold uppercase tracking-wide text-slate-500 leading-none">Branch</p>
              <p class="text-[10px] font-bold text-slate-800 truncate leading-tight">{{ appStore.branchName }}</p>
            </div>
          </div>
          <div class="flex items-center gap-1.5 rounded-lg border border-[#bfdbfe] bg-white/80 px-2 py-1">
            <span class="inline-flex h-5 w-5 items-center justify-center rounded-md bg-violet-100 text-violet-700 border border-violet-200">
              <PosIcon name="reports" :size="11" />
            </span>
            <div class="min-w-0">
              <p class="text-[8px] font-bold uppercase tracking-wide text-slate-500 leading-none">Today</p>
              <p class="text-[10px] font-bold text-slate-800 truncate leading-tight">{{ todayLabel }}</p>
            </div>
          </div>
        </div>

        <button
          type="button"
          @click="handleLogout"
          class="mt-1.5 w-full inline-flex items-center justify-center gap-1.5 rounded-lg border border-rose-200 bg-gradient-to-r from-rose-50 to-red-50 px-2 py-1.5 text-[11px] font-extrabold text-rose-700 hover:from-rose-600 hover:to-red-600 hover:text-white hover:border-rose-600 transition-all duration-150 cursor-pointer shadow-sm"
        >
          <svg class="h-3.5 w-3.5" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
            <path d="M9 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h4" /><path d="M16 17l5-5-5-5" /><path d="M21 12H9" />
          </svg>
          Logout
        </button>
      </div>

      <div v-else class="flex flex-col items-center gap-1 py-1">
        <div class="inline-flex h-8 w-8 items-center justify-center rounded-lg bg-gradient-to-br from-blue-600 to-indigo-700 text-white text-[10px] font-bold shadow-sm" :title="appStore.userName">
          {{ appStore.userInitials }}
        </div>
        <button
          type="button"
          @click="handleLogout"
          title="Logout"
          class="inline-flex h-8 w-8 items-center justify-center rounded-lg border border-rose-200 bg-rose-50 text-rose-600 hover:bg-rose-600 hover:text-white hover:border-rose-600 transition-colors cursor-pointer"
        >
          <svg class="h-4 w-4" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
            <path d="M9 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h4" /><path d="M16 17l5-5-5-5" /><path d="M21 12H9" />
          </svg>
        </button>
      </div>
    </div>
  </aside>
</template>
