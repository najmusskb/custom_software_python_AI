<script setup>
import { computed, ref, watch } from "vue";
import { useRoute, useRouter } from "vue-router";
import { useAppStore } from "@/stores/app";
import { useAuthStore } from "@/stores/auth";
import PosIcon from "@/components/PosIcon.vue";
import { navGroups } from "@/data/navigation.js";

const appStore = useAppStore();
const auth = useAuthStore();
const route = useRoute();
const router = useRouter();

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
  auth.logout();
  router.push("/login");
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

    <div class="flex h-10 w-full items-center justify-between gap-1 border-b border-[#93c5fd] bg-[#dbeafe] px-1">
      <template v-if="!appStore.sidebarCollapsed">
        <RouterLink
          v-for="q in quickLinks"
          :key="q.to"
          :to="q.to"
          :title="q.label"
          @click="appStore.closeMobileSidebar"
          class="inline-flex h-7 flex-1 items-center justify-center rounded-md border transition-all duration-150 hover:-translate-y-px"
          :class="q.cls"
        >
          <PosIcon :name="q.icon" :size="13" />
        </RouterLink>
      </template>
      <button
        type="button"
        class="hidden lg:inline-flex h-7 w-7 shrink-0 items-center justify-center rounded-md border border-[#93c5fd] bg-white/60 text-slate-700 hover:bg-[#1e40af] hover:text-white hover:border-[#1e40af] transition-colors cursor-pointer"
        :class="appStore.sidebarCollapsed ? 'mx-auto' : ''"
        :title="appStore.sidebarCollapsed ? 'Expand sidebar' : 'Collapse sidebar'"
        @click="appStore.toggleSidebar"
      >
        <PosIcon :name="appStore.sidebarCollapsed ? 'chevrons-right' : 'chevrons-left'" :size="14" />
      </button>
      <button
        type="button"
        class="lg:hidden inline-flex h-7 w-7 shrink-0 items-center justify-center rounded-md border border-[#93c5fd] bg-white/60 text-slate-600 hover:bg-white cursor-pointer"
        @click="appStore.closeMobileSidebar"
      >
        <svg class="h-4 w-4" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M6 6l12 12M18 6 6 18"/></svg>
      </button>
    </div>

    <div v-if="appStore.sidebarCollapsed" class="border-b border-[#93c5fd] bg-[#dbeafe] px-1 py-1">
      <div class="flex flex-col items-center gap-1">
        <RouterLink
          v-for="q in quickLinks"
          :key="q.to"
          :to="q.to"
          :title="q.label"
          @click="appStore.closeMobileSidebar"
          class="inline-flex h-9 w-9 items-center justify-center rounded-lg border transition-all duration-150 hover:-translate-y-px"
          :class="q.cls"
        >
          <PosIcon :name="q.icon" :size="15" />
        </RouterLink>
      </div>
    </div>

    <nav class="flex-1 min-h-0 flex flex-col overflow-y-auto px-1 py-1 space-y-0 bg-[#dbeafe]" aria-label="Main Navigation">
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

      <div v-if="!appStore.sidebarCollapsed" class="mt-auto flex justify-center pb-1 pt-3">
        <div class="robot-float relative">
          <div class="pointer-events-none absolute left-1/2 top-1/2 h-28 w-28 -translate-x-1/2 -translate-y-1/2 rounded-full bg-indigo-400/30 blur-2xl"></div>
          <div class="pointer-events-none absolute left-0 top-6 h-14 w-14 rounded-full bg-cyan-400/40 blur-2xl"></div>
          <div class="pointer-events-none absolute bottom-2 right-0 h-14 w-14 rounded-full bg-fuchsia-400/40 blur-2xl"></div>
          <svg class="relative h-[160px] w-[160px]" viewBox="0 0 160 160" fill="none" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
            <defs>
              <linearGradient id="sbHead" x1="40" y1="36" x2="120" y2="98" gradientUnits="userSpaceOnUse">
                <stop stop-color="#ffffff" />
                <stop offset="0.5" stop-color="#dbeafe" />
                <stop offset="1" stop-color="#a5b4fc" />
              </linearGradient>
              <linearGradient id="sbFace" x1="50" y1="46" x2="110" y2="84" gradientUnits="userSpaceOnUse">
                <stop stop-color="#0b1220" />
                <stop offset="1" stop-color="#1e1b4b" />
              </linearGradient>
              <linearGradient id="sbBody" x1="54" y1="100" x2="106" y2="138" gradientUnits="userSpaceOnUse">
                <stop stop-color="#38bdf8" />
                <stop offset="0.5" stop-color="#6366f1" />
                <stop offset="1" stop-color="#a855f7" />
              </linearGradient>
              <linearGradient id="sbArm" x1="0" y1="104" x2="0" y2="136" gradientUnits="userSpaceOnUse">
                <stop stop-color="#818cf8" />
                <stop offset="1" stop-color="#6366f1" />
              </linearGradient>
              <linearGradient id="sbEar" x1="0" y1="54" x2="0" y2="78" gradientUnits="userSpaceOnUse">
                <stop stop-color="#a78bfa" />
                <stop offset="1" stop-color="#6366f1" />
              </linearGradient>
              <radialGradient id="sbAntenna" cx="0.5" cy="0.5" r="0.5">
                <stop stop-color="#6ee7b7" />
                <stop offset="1" stop-color="#10b981" />
              </radialGradient>
              <radialGradient id="sbBotGlow" cx="0.5" cy="0.5" r="0.5">
                <stop stop-color="#22d3ee" stop-opacity="0.4" />
                <stop offset="1" stop-color="#22d3ee" stop-opacity="0" />
              </radialGradient>
            </defs>

            <circle cx="80" cy="80" r="70" fill="url(#sbBotGlow)" />
            <ellipse cx="80" cy="150" rx="36" ry="7" fill="#4338ca" opacity="0.25" />

            <path d="M24 34l2.2 5.4 5.4 2.2-5.4 2.2L24 49.2l-2.2-5.4-5.4-2.2 5.4-2.2z" fill="#67e8f9" class="robot-spark" />
            <path d="M138 56l1.8 4.4 4.4 1.8-4.4 1.8-1.8 4.4-1.8-4.4-4.4-1.8 4.4-1.8z" fill="#f0abfc" class="robot-spark robot-spark-2" />
            <path d="M126 124l1.5 3.7 3.7 1.5-3.7 1.5-1.5 3.7-1.5-3.7-3.7-1.5 3.7-1.5z" fill="#fcd34d" class="robot-spark robot-spark-3" />

            <line x1="80" y1="26" x2="80" y2="38" stroke="#a5b4fc" stroke-width="3.5" stroke-linecap="round" />
            <circle cx="80" cy="21" r="9" fill="#34d399" opacity="0.25" />
            <circle cx="80" cy="21" r="5.5" fill="url(#sbAntenna)" class="robot-antenna" />

            <rect x="31" y="54" width="9" height="24" rx="4.5" fill="url(#sbEar)" />
            <rect x="120" y="54" width="9" height="24" rx="4.5" fill="url(#sbEar)" />

            <rect x="40" y="36" width="80" height="62" rx="21" fill="url(#sbHead)" />
            <ellipse cx="60" cy="47" rx="15" ry="6" fill="#ffffff" opacity="0.55" />
            <rect x="50" y="46" width="60" height="38" rx="14" fill="url(#sbFace)" stroke="#4338ca" stroke-width="1.5" />

            <g class="robot-eye">
              <circle cx="68" cy="63" r="6.5" fill="#22d3ee" />
              <circle cx="70.5" cy="60.5" r="2" fill="#ffffff" />
            </g>
            <g class="robot-eye">
              <circle cx="92" cy="63" r="6.5" fill="#22d3ee" />
              <circle cx="94.5" cy="60.5" r="2" fill="#ffffff" />
            </g>
            <circle cx="57" cy="74" r="3.5" fill="#f472b6" opacity="0.5" />
            <circle cx="103" cy="74" r="3.5" fill="#f472b6" opacity="0.5" />
            <path d="M70 73.5q10 7.5 20 0" stroke="#22d3ee" stroke-width="2.8" stroke-linecap="round" />

            <rect x="71" y="96" width="18" height="9" rx="4" fill="#818cf8" />

            <rect x="54" y="100" width="52" height="38" rx="14" fill="url(#sbBody)" />
            <ellipse cx="68" cy="108" rx="8" ry="4" fill="#ffffff" opacity="0.25" />
            <rect x="65" y="109" width="30" height="18" rx="7" fill="#0f172a" opacity="0.55" />
            <circle cx="73" cy="118" r="2.8" fill="#22d3ee" class="robot-chest" />
            <circle cx="80" cy="118" r="2.8" fill="#f472b6" class="robot-chest" />
            <circle cx="87" cy="118" r="2.8" fill="#fbbf24" class="robot-chest" />

            <rect x="42" y="104" width="10" height="26" rx="5" fill="url(#sbArm)" />
            <circle cx="47" cy="133" r="5.5" fill="#a5b4fc" />

            <g transform="rotate(-135 113 104)">
              <g class="robot-wave">
                <rect x="108" y="104" width="10" height="26" rx="5" fill="url(#sbArm)" />
                <circle cx="113" cy="133" r="5.5" fill="#a5b4fc" />
              </g>
            </g>
          </svg>
        </div>
      </div>
    </nav>

    <div class="shrink-0 border-t border-[#93c5fd] bg-[#dbeafe] p-1">
      <div v-if="!appStore.sidebarCollapsed" class="rounded-xl border border-[#93c5fd] bg-gradient-to-br from-[#eff6ff] via-white to-[#dbeafe] p-1.5 shadow-sm">
        <div class="flex items-center gap-2 px-0.5">
          <div class="inline-flex h-9 w-9 shrink-0 items-center justify-center rounded-xl bg-gradient-to-br from-blue-600 to-indigo-700 text-white text-[11px] font-extrabold shadow-md shadow-blue-300/50 ring-2 ring-white">
            {{ auth.initials }}
          </div>
          <div class="min-w-0 flex-1">
            <p class="text-[12px] font-extrabold text-slate-900 truncate leading-tight">{{ auth.displayName }}</p>
            <p class="text-[9px] font-bold text-blue-600 mt-0.5">{{ auth.roleLabel }}</p>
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
        <div class="inline-flex h-8 w-8 items-center justify-center rounded-lg bg-gradient-to-br from-blue-600 to-indigo-700 text-white text-[10px] font-bold shadow-sm" :title="auth.displayName">
          {{ auth.initials }}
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

<style scoped>
.robot-float {
  animation: sbRobotFloat 3.6s ease-in-out infinite;
}
.robot-eye {
  transform-box: fill-box;
  transform-origin: center;
  animation: sbRobotBlink 4.4s infinite;
}
.robot-antenna {
  transform-box: fill-box;
  transform-origin: center;
  animation: sbAntennaPulse 1.8s ease-in-out infinite;
}
.robot-chest {
  animation: sbChestPulse 2.4s ease-in-out infinite;
}
.robot-spark {
  transform-box: fill-box;
  transform-origin: center;
  animation: sbSpark 2.6s ease-in-out infinite;
}
.robot-spark-2 {
  animation-delay: 0.6s;
}
.robot-spark-3 {
  animation-delay: 1.2s;
}
.robot-wave {
  transform-box: fill-box;
  transform-origin: 50% 0%;
  animation: sbWave 1.8s ease-in-out infinite;
}

@keyframes sbRobotFloat {
  0%,
  100% {
    transform: translateY(0);
  }
  50% {
    transform: translateY(-4px);
  }
}
@keyframes sbRobotBlink {
  0%,
  90%,
  100% {
    transform: scaleY(1);
  }
  94% {
    transform: scaleY(0.1);
  }
}
@keyframes sbAntennaPulse {
  0%,
  100% {
    opacity: 1;
    transform: scale(1);
  }
  50% {
    opacity: 0.5;
    transform: scale(0.8);
  }
}
@keyframes sbChestPulse {
  0%,
  100% {
    opacity: 1;
  }
  50% {
    opacity: 0.45;
  }
}
@keyframes sbSpark {
  0%,
  100% {
    opacity: 0.3;
    transform: scale(0.8);
  }
  50% {
    opacity: 1;
    transform: scale(1.25);
  }
}
@keyframes sbWave {
  0%,
  100% {
    transform: rotate(-16deg);
  }
  50% {
    transform: rotate(14deg);
  }
}
</style>
