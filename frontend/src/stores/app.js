import { defineStore } from "pinia";
import { computed, ref } from "vue";
import { fetchBranches, fetchCompanyProfile, fetchDashboardInfo } from "@/services/api";

export const useAppStore = defineStore("app", () => {
  const brandName = ref("SakibPos");
  const companyName = ref("Sakib Retail Ltd.");
  const logoUrl = ref("");
  const tagline = ref("");
  const branchName = ref("Main Branch");
  const branches = ref([]);
  const currentBranchId = ref(null);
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

  const displayName = computed(
    () => brandName.value || companyName.value || "POS"
  );

  const brandInitial = computed(
    () => (displayName.value || "P").trim().charAt(0).toUpperCase() || "P"
  );

  function applyBranding() {
    if (typeof document === "undefined") return;
    let link = document.getElementById("app-favicon");
    if (!link) {
      link = document.createElement("link");
      link.id = "app-favicon";
      link.rel = "icon";
      document.head.appendChild(link);
    }
    if (logoUrl.value) {
      const url = logoUrl.value.toLowerCase();
      link.setAttribute(
        "type",
        url.endsWith(".svg")
          ? "image/svg+xml"
          : url.endsWith(".jpg") || url.endsWith(".jpeg")
          ? "image/jpeg"
          : "image/png"
      );
      link.setAttribute("href", logoUrl.value);
    } else {
      link.setAttribute("type", "image/svg+xml");
      link.setAttribute("href", "/favicon.svg");
    }
  }

  function setBranding(data) {
    if (!data) return;
    if (data.company_name) companyName.value = data.company_name;
    if (data.brand_name) brandName.value = data.brand_name;
    else if (data.company_name) brandName.value = data.company_name;
    if (data.logo_url !== undefined) logoUrl.value = data.logo_url || "";
    if (data.tagline !== undefined) tagline.value = data.tagline || "";
    applyBranding();
  }

  async function loadBranding() {
    try {
      const data = await fetchCompanyProfile();
      setBranding(data);
    } catch {
      // Keep local defaults when backend is offline
    }
  }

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

  function setCurrentBranch(branch) {
    if (!branch) return;
    currentBranchId.value = branch.id;
    branchName.value = branch.branch_name || "Main Branch";
    try {
      localStorage.setItem("currentBranchId", String(branch.id));
    } catch {}
  }

  function switchBranch(id) {
    const branch = branches.value.find((b) => String(b.id) === String(id));
    if (branch) setCurrentBranch(branch);
  }

  async function loadBranches() {
    try {
      const list = await fetchBranches();
      branches.value = Array.isArray(list) ? list : [];
      if (branches.value.length === 0) {
        currentBranchId.value = null;
        return;
      }
      let saved = null;
      try {
        saved = localStorage.getItem("currentBranchId");
      } catch {}
      const match =
        branches.value.find((b) => String(b.id) === String(saved)) ||
        branches.value.find((b) => b.is_active) ||
        branches.value[0];
      setCurrentBranch(match);
    } catch {
      // keep default when backend offline
    }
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
    logoUrl,
    tagline,
    displayName,
    brandInitial,
    branchName,
    branches,
    currentBranchId,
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
    setBranding,
    loadBranding,
    applyBranding,
    loadBranches,
    setCurrentBranch,
    switchBranch,
  };
});
