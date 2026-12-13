import { defineStore } from "pinia";
import { computed, ref } from "vue";
import { fetchDashboardInfo } from "@/services/api";

export const useAppStore = defineStore("app", () => {
  const brandName = ref("SakibPos");
  const companyName = ref("Sakib Retail Ltd.");
  const branchName = ref("Main Branch");
  const userName = ref("Sakib");
  const sidebarCollapsed = ref(false);
  const mobileSidebarOpen = ref(false);
  const searchQuery = ref("");
  const lastShortcutTriggered = ref("");
  const darkMode = ref(false);

  function applyTheme() {
    const root = document.documentElement;
    if (darkMode.value) {
      root.classList.add("dark");
      root.style.colorScheme = "dark";
    } else {
      root.classList.remove("dark");
      root.style.colorScheme = "light";
    }
    try {
      localStorage.setItem("theme", darkMode.value ? "dark" : "light");
    } catch {}
  }

  function initTheme() {
    let saved = null;
    try {
      saved = localStorage.getItem("theme");
    } catch {}
    if (saved === "dark" || saved === "light") {
      darkMode.value = saved === "dark";
    } else if (typeof window !== "undefined" && window.matchMedia) {
      darkMode.value = window.matchMedia("(prefers-color-scheme: dark)").matches;
    }
    applyTheme();
  }

  function toggleDarkMode() {
    darkMode.value = !darkMode.value;
    applyTheme();
  }

  const userInitials = computed(() =>
    userName.value
      .split(" ")
      .filter(Boolean)
      .slice(0, 2)
      .map((part) => part[0]?.toUpperCase())
      .join("") || "SK"
  );

  function toggleSidebar() {
    sidebarCollapsed.value = !sidebarCollapsed.value;
  }

  function toggleMobileSidebar() {
    mobileSidebarOpen.value = !mobileSidebarOpen.value;
  }

  function closeMobileSidebar() {
    mobileSidebarOpen.value = false;
  }

  function notifyShortcut(label) {
    lastShortcutTriggered.value = label;
    setTimeout(() => {
      if (lastShortcutTriggered.value === label) {
        lastShortcutTriggered.value = "";
      }
    }, 1800);
  }

  async function loadDashboardMetadata() {
    try {
      const data = await fetchDashboardInfo();
      if (data.company_name) companyName.value = data.company_name;
      if (data.branch_name) branchName.value = data.branch_name;
    } catch {
      // Keep local SaaS defaults when backend is offline
    }
  }

  return {
    brandName,
    companyName,
    branchName,
    userName,
    userInitials,
    sidebarCollapsed,
    mobileSidebarOpen,
    searchQuery,
    lastShortcutTriggered,
    darkMode,
    toggleDarkMode,
    initTheme,
    toggleSidebar,
    toggleMobileSidebar,
    closeMobileSidebar,
    notifyShortcut,
    loadDashboardMetadata,
  };
});
