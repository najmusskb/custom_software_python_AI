<script setup>
import { computed, ref } from "vue";
import { useRoute } from "vue-router";
import PosIcon from "@/components/PosIcon.vue";

const route = useRoute();

const q = ref("");
const activeFilter = ref("All");

const filters = ["All", "Today", "This Week", "This Month"];

const moduleTitle = computed(() => route.meta.module || "Module");
const pageTitle = computed(() => route.meta.title || "Page");
const pageDescription = computed(
  () => route.meta.description || "Manage records, review status, and take action with confidence."
);
const pageIcon = computed(() => route.meta.icon || "dashboard");

const moduleAccent = {
  "Sales Module": { chip: "bg-emerald-50 text-emerald-700 ring-emerald-200", icon: "bg-emerald-100 text-emerald-700", bar: "from-emerald-500 to-teal-500" },
  "Purchase Module": { chip: "bg-blue-50 text-blue-700 ring-blue-200", icon: "bg-blue-100 text-blue-700", bar: "from-blue-500 to-indigo-500" },
  "Accounts Module": { chip: "bg-violet-50 text-violet-700 ring-violet-200", icon: "bg-violet-100 text-violet-700", bar: "from-violet-500 to-fuchsia-500" },
  "HR & Payroll": { chip: "bg-teal-50 text-teal-700 ring-teal-200", icon: "bg-teal-100 text-teal-700", bar: "from-teal-500 to-cyan-500" },
  "Reports Module": { chip: "bg-rose-50 text-rose-700 ring-rose-200", icon: "bg-rose-100 text-rose-700", bar: "from-rose-500 to-orange-500" },
  "Administration": { chip: "bg-slate-100 text-slate-700 ring-slate-200", icon: "bg-slate-200 text-slate-700", bar: "from-slate-600 to-slate-500" },
  "Business Monitor": { chip: "bg-cyan-50 text-cyan-700 ring-cyan-200", icon: "bg-cyan-100 text-cyan-700", bar: "from-cyan-500 to-sky-500" },
  Dashboard: { chip: "bg-amber-50 text-amber-700 ring-amber-200", icon: "bg-amber-100 text-amber-700", bar: "from-amber-500 to-orange-500" },
};

const accent = computed(() => moduleAccent[moduleTitle.value] || moduleAccent["Dashboard"]);

const stats = computed(() => [
  { label: "Total Records", value: "128", note: "All time", tone: "text-slate-800", dot: "bg-slate-400" },
  { label: "This Month", value: "24", note: "+12% vs last", tone: "text-emerald-700", dot: "bg-emerald-500" },
  { label: "Pending", value: "5", note: "Needs action", tone: "text-amber-700", dot: "bg-amber-500" },
  { label: "Value", value: "৳ 84,520", note: "Current period", tone: "text-blue-700", dot: "bg-blue-500" },
]);

const columns = computed(() => {
  const t = pageTitle.value.toLowerCase();
  if (t.includes("payment") || t.includes("salary payment"))
    return ["#", "Date", "Reference", "Party / Employee", "Method", "Amount", "Status"];
  if (t.includes("ledger") || t.includes("statement") || t.includes("balance sheet"))
    return ["#", "Date", "Description", "Debit", "Credit", "Balance", "Status"];
  if (t.includes("entry") || t.includes("add ") || t.includes("create"))
    return ["#", "Date", "Reference", "Details", "Created By", "Amount / Qty", "Status"];
  if (t.includes("list") || t.includes("employee") || t.includes("customer") || t.includes("supplier") || t.includes("product"))
    return ["#", "ID / Code", "Name", "Contact / Category", "Balance / Info", "Updated", "Status"];
  if (t.includes("due"))
    return ["#", "Party", "Contact", "Total", "Paid", "Due Amount", "Status"];
  if (t.includes("invoice") || t.includes("quotation"))
    return ["#", "Invoice No", "Date", "Party", "Items", "Total", "Status"];
  if (t.includes("stock") || t.includes("re-order") || t.includes("damage"))
    return ["#", "Product / SKU", "Category", "Qty", "Unit", "Value", "Status"];
  if (t.includes("report") || t.includes("record") || t.includes("return"))
    return ["#", "Date", "Reference", "Description", "Type", "Amount", "Status"];
  return ["#", "Date", "Reference", "Description", "Type", "Amount", "Status"];
});

const sampleRows = [
  { c1: "01", c2: "03 Dec 2026", c3: "REF-1001", c4: "Walk-in Customer", c5: "Cash", c6: "৳ 4,850", status: "Completed" },
  { c1: "02", c2: "03 Dec 2026", c3: "REF-1002", c4: "Karim Traders", c5: "Bank", c6: "৳ 18,200", status: "Pending" },
  { c1: "03", c2: "02 Dec 2026", c3: "REF-1003", c4: "Nusrat Jahan", c5: "bKash", c6: "৳ 2,490", status: "Completed" },
  { c1: "04", c2: "02 Dec 2026", c3: "REF-1004", c4: "Rahman Enterprise", c5: "Credit", c6: "৳ 11,600", status: "Partial" },
  { c1: "05", c2: "01 Dec 2026", c3: "REF-1005", c4: "Al-Madina Store", c5: "Cash", c6: "৳ 7,300", status: "Completed" },
  { c1: "06", c2: "01 Dec 2026", c3: "REF-1006", c4: "City Mart", c5: "Bank", c6: "৳ 22,150", status: "Pending" },
  { c1: "07", c2: "30 Nov 2026", c3: "REF-1007", c4: "Bismillah Store", c5: "Cash", c6: "৳ 3,980", status: "Completed" },
  { c1: "08", c2: "30 Nov 2026", c3: "REF-1008", c4: "Sadia Enterprise", c5: "Nagad", c6: "৳ 6,740", status: "Cancelled" },
];

const filteredRows = computed(() => {
  const term = q.value.trim().toLowerCase();
  if (!term) return sampleRows;
  return sampleRows.filter((r) =>
    [r.c1, r.c2, r.c3, r.c4, r.c5, r.c6, r.status].some((v) => v.toLowerCase().includes(term))
  );
});

function statusClass(s) {
  const k = s.toLowerCase();
  if (k === "completed" || k === "paid" || k === "active") return "bg-emerald-50 text-emerald-700 ring-emerald-200";
  if (k === "pending" || k === "partial" || k === "due") return "bg-amber-50 text-amber-700 ring-amber-200";
  if (k === "cancelled" || k === "inactive") return "bg-rose-50 text-rose-700 ring-rose-200";
  return "bg-slate-100 text-slate-600 ring-slate-200";
}

const isEntryPage = computed(() => {
  const t = pageTitle.value.toLowerCase();
  return t.includes("entry") || t.startsWith("add ") || t.startsWith("create ");
});
</script>

<template>
  <div class="space-y-3">
    <!-- Page header -->
    <div class="rounded-xl border border-slate-200 bg-white shadow-sm overflow-hidden">
      <div class="h-1 w-full bg-gradient-to-r" :class="accent.bar"></div>
      <div class="p-4 sm:p-5">
        <div class="flex flex-col gap-4 lg:flex-row lg:items-start lg:justify-between">
          <div class="flex items-start gap-3 min-w-0">
            <span class="inline-flex h-11 w-11 shrink-0 items-center justify-center rounded-xl" :class="accent.icon">
              <PosIcon :name="pageIcon" :size="20" />
            </span>
            <div class="min-w-0">
              <div class="flex flex-wrap items-center gap-2">
                <p class="text-[11px] font-bold uppercase tracking-wider text-slate-400">{{ moduleTitle }}</p>
                <span class="inline-flex items-center rounded-full px-2 py-0.5 text-[10px] font-semibold ring-1" :class="accent.chip">Live Module</span>
              </div>
              <h1 class="mt-1 text-xl sm:text-2xl font-extrabold tracking-tight text-slate-900">{{ pageTitle }}</h1>
              <p class="mt-1 text-[13px] text-slate-500 max-w-2xl">{{ pageDescription }}</p>
            </div>
          </div>

          <div class="flex flex-wrap items-center gap-2 shrink-0">
            <button class="inline-flex items-center gap-1.5 rounded-lg border border-slate-200 bg-white px-3 py-2 text-[12px] font-semibold text-slate-700 hover:bg-slate-50 transition-colors cursor-pointer">
              <svg class="h-4 w-4 text-slate-500" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M12 3v12m0 0 4-4m-4 4-4-4M4 17v2h16v-2"/></svg>
              Export
            </button>
            <button class="inline-flex items-center gap-1.5 rounded-lg border border-slate-200 bg-white px-3 py-2 text-[12px] font-semibold text-slate-700 hover:bg-slate-50 transition-colors cursor-pointer">
              <svg class="h-4 w-4 text-slate-500" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M6 9V3h12v6M6 17h12v4H6zM6 13h12v4H6z"/></svg>
              Print
            </button>
            <button class="inline-flex items-center gap-1.5 rounded-lg bg-amber-500 px-3.5 py-2 text-[12px] font-bold text-white shadow-sm hover:bg-amber-600 transition-colors cursor-pointer">
              <svg class="h-4 w-4" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M12 5v14M5 12h14"/></svg>
              {{ isEntryPage ? 'New Entry' : 'Add New' }}
            </button>
          </div>
        </div>

        <!-- Quick stats -->
        <div class="mt-4 grid grid-cols-2 xl:grid-cols-4 gap-2.5">
          <div
            v-for="s in stats"
            :key="s.label"
            class="rounded-lg border border-slate-200 bg-slate-50/60 px-3.5 py-3"
          >
            <div class="flex items-center justify-between gap-2">
              <p class="text-[11px] font-semibold text-slate-500">{{ s.label }}</p>
              <span class="h-1.5 w-1.5 rounded-full" :class="s.dot"></span>
            </div>
            <p class="mt-1 text-lg font-extrabold tracking-tight" :class="s.tone">{{ s.value }}</p>
            <p class="text-[10px] text-slate-400 mt-0.5">{{ s.note }}</p>
          </div>
        </div>
      </div>
    </div>

    <!-- Filters + table -->
    <div class="rounded-xl border border-slate-200 bg-white shadow-sm">
      <div class="flex flex-col gap-3 border-b border-slate-200 px-4 py-3 sm:flex-row sm:items-center sm:justify-between">
        <div class="flex items-center gap-1.5 flex-wrap">
          <button
            v-for="f in filters"
            :key="f"
            @click="activeFilter = f"
            :class="[
              'rounded-md px-2.5 py-1.5 text-[11px] font-semibold transition-colors cursor-pointer',
              activeFilter === f ? 'bg-slate-900 text-white' : 'text-slate-600 hover:bg-slate-100',
            ]"
          >
            {{ f }}
          </button>
        </div>

        <div class="flex items-center gap-2 w-full sm:w-auto">
          <div class="relative flex-1 sm:w-72">
            <svg class="pointer-events-none absolute left-2.5 top-1/2 -translate-y-1/2 h-4 w-4 text-slate-400" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg>
            <input
              v-model="q"
              type="text"
              :placeholder="`Search ${pageTitle.toLowerCase()}...`"
              class="w-full rounded-lg border border-slate-200 bg-slate-50 py-2 pl-8 pr-3 text-[12px] text-slate-700 placeholder:text-slate-400 outline-none focus:border-amber-400 focus:bg-white focus:ring-2 focus:ring-amber-100"
            />
          </div>
          <button class="inline-flex h-9 w-9 items-center justify-center rounded-lg border border-slate-200 text-slate-500 hover:bg-slate-50 cursor-pointer" title="More filters">
            <svg class="h-4 w-4" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M4 6h16M7 12h10M10 18h4"/></svg>
          </button>
        </div>
      </div>

      <div class="overflow-x-auto">
        <table class="min-w-full text-left">
          <thead>
            <tr class="border-b border-slate-200 bg-slate-50/80">
              <th
                v-for="col in columns"
                :key="col"
                class="px-4 py-3 text-[11px] font-bold uppercase tracking-wider text-slate-500 whitespace-nowrap"
              >
                {{ col }}
              </th>
              <th class="px-4 py-3 text-[11px] font-bold uppercase tracking-wider text-slate-500 text-right">Action</th>
            </tr>
          </thead>
          <tbody class="divide-y divide-slate-100">
            <tr v-for="row in filteredRows" :key="row.c1 + row.c3" class="hover:bg-amber-50/30 transition-colors">
              <td class="px-4 py-3 text-[12px] text-slate-500 whitespace-nowrap">{{ row.c1 }}</td>
              <td class="px-4 py-3 text-[12px] text-slate-700 whitespace-nowrap">{{ row.c2 }}</td>
              <td class="px-4 py-3 text-[12px] font-semibold text-slate-800 whitespace-nowrap">{{ row.c3 }}</td>
              <td class="px-4 py-3 text-[12px] text-slate-700 whitespace-nowrap">{{ row.c4 }}</td>
              <td class="px-4 py-3 text-[12px] text-slate-600 whitespace-nowrap">{{ row.c5 }}</td>
              <td class="px-4 py-3 text-[12px] font-semibold text-slate-800 whitespace-nowrap tabular-nums">{{ row.c6 }}</td>
              <td class="px-4 py-3 whitespace-nowrap">
                <span class="inline-flex items-center rounded-full px-2 py-0.5 text-[10px] font-semibold ring-1" :class="statusClass(row.status)">
                  {{ row.status }}
                </span>
              </td>
              <td class="px-4 py-3 text-right whitespace-nowrap">
                <button class="inline-flex items-center rounded-md px-2 py-1 text-[11px] font-semibold text-amber-700 hover:bg-amber-50 cursor-pointer">View</button>
                <button class="inline-flex items-center rounded-md px-2 py-1 text-[11px] font-semibold text-slate-600 hover:bg-slate-100 cursor-pointer">Edit</button>
              </td>
            </tr>
            <tr v-if="filteredRows.length === 0">
              <td :colspan="columns.length + 1" class="px-4 py-14 text-center">
                <div class="mx-auto max-w-sm">
                  <div class="mx-auto mb-3 flex h-11 w-11 items-center justify-center rounded-full bg-slate-100 text-slate-400">
                    <PosIcon name="reports" :size="20" />
                  </div>
                  <p class="text-[13px] font-semibold text-slate-700">No records found</p>
                  <p class="mt-1 text-[12px] text-slate-500">Try a different search term or create a new entry to get started.</p>
                </div>
              </td>
            </tr>
          </tbody>
        </table>
      </div>

      <div class="flex flex-col gap-2 sm:flex-row sm:items-center sm:justify-between border-t border-slate-200 px-4 py-3 bg-slate-50/60">
        <p class="text-[11px] text-slate-500">
          Showing <span class="font-semibold text-slate-700">{{ filteredRows.length }}</span> of
          <span class="font-semibold text-slate-700">{{ sampleRows.length }}</span> records
        </p>
        <div class="flex items-center gap-1">
          <button class="rounded-md border border-slate-200 bg-white px-2.5 py-1.5 text-[11px] font-semibold text-slate-500 hover:bg-slate-50 cursor-pointer">Prev</button>
          <button class="rounded-md bg-amber-500 px-2.5 py-1.5 text-[11px] font-bold text-white cursor-pointer">1</button>
          <button class="rounded-md border border-slate-200 bg-white px-2.5 py-1.5 text-[11px] font-semibold text-slate-600 hover:bg-slate-50 cursor-pointer">2</button>
          <button class="rounded-md border border-slate-200 bg-white px-2.5 py-1.5 text-[11px] font-semibold text-slate-600 hover:bg-slate-50 cursor-pointer">Next</button>
        </div>
      </div>
    </div>
  </div>
</template>
