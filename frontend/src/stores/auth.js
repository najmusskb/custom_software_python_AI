import { defineStore } from "pinia";
import { computed, ref } from "vue";

const STORAGE_KEY = "pos_auth_user";

function readStored() {
  try {
    const raw = localStorage.getItem(STORAGE_KEY);
    return raw ? JSON.parse(raw) : null;
  } catch {
    return null;
  }
}

export const useAuthStore = defineStore("auth", () => {
  const user = ref(readStored());

  const isLoggedIn = computed(() => !!user.value);
  const isAdmin = computed(() => ["super_admin", "admin"].includes(user.value?.user_type));
  const displayName = computed(() => user.value?.full_name || user.value?.username || "User");
  const roleLabel = computed(() => {
    const t = user.value?.user_type;
    if (t === "super_admin") return "Super Admin";
    if (t === "admin") return "Admin";
    if (t === "entry_user") return "Entry User";
    if (t === "user") return "User";
    return "Guest";
  });
  const initials = computed(() => {
    const name = displayName.value.trim();
    return name.split(" ").filter(Boolean).slice(0, 2).map((p) => p[0]?.toUpperCase()).join("") || "U";
  });

  function setUser(u) {
    user.value = u;
    try {
      if (u) localStorage.setItem(STORAGE_KEY, JSON.stringify(u));
      else localStorage.removeItem(STORAGE_KEY);
    } catch {}
  }

  function logout() {
    setUser(null);
  }

  return { user, isLoggedIn, isAdmin, displayName, roleLabel, initials, setUser, logout };
});
