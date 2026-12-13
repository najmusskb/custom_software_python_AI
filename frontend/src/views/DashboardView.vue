<script setup>
const shortcuts = [
  {
    name: "POS Sale",
    to: "/sales/pos-sale",
    image: "https://img.icons8.com/3d-fluency/94/cash-register.png",
    bg: "bg-emerald-50",
    border: "border-emerald-200",
    hover: "hover:border-emerald-500 hover:bg-emerald-100",
    title: "text-emerald-900",
  },
  {
    name: "Sales Entry",
    to: "/sales-entry",
    image: "https://img.icons8.com/3d-fluency/94/bill.png",
    bg: "bg-sky-50",
    border: "border-sky-200",
    hover: "hover:border-sky-500 hover:bg-sky-100",
    title: "text-sky-900",
  },
  {
    name: "Purchase",
    to: "/purchase/entry",
    image: "https://img.icons8.com/3d-fluency/94/shopping-cart.png",
    bg: "bg-blue-50",
    border: "border-blue-200",
    hover: "hover:border-blue-500 hover:bg-blue-100",
    title: "text-blue-900",
  },
  {
    name: "Cash View",
    to: "/accounts/cash-view",
    image: "https://img.icons8.com/3d-fluency/94/money-bag.png",
    bg: "bg-violet-50",
    border: "border-violet-200",
    hover: "hover:border-violet-500 hover:bg-violet-100",
    title: "text-violet-900",
  },
  {
    name: "Expense",
    to: "/accounts/expense-income-entry",
    image: "https://img.icons8.com/3d-fluency/94/calculator.png",
    bg: "bg-amber-50",
    border: "border-amber-200",
    hover: "hover:border-amber-500 hover:bg-amber-100",
    title: "text-amber-900",
  },
  {
    name: "Reports",
    to: "/reports/profit-loss",
    image: "https://img.icons8.com/3d-fluency/94/combo-chart.png",
    bg: "bg-rose-50",
    border: "border-rose-200",
    hover: "hover:border-rose-500 hover:bg-rose-100",
    title: "text-rose-900",
  },
  {
    name: "Sale Return",
    to: "/sales/return",
    image: "https://img.icons8.com/3d-fluency/94/undo.png",
    bg: "bg-teal-50",
    border: "border-teal-200",
    hover: "hover:border-teal-500 hover:bg-teal-100",
    title: "text-teal-900",
  },
  {
    name: "Sales Record",
    to: "/sales/record",
    image: "https://img.icons8.com/3d-fluency/94/sales-performance.png",
    bg: "bg-indigo-50",
    border: "border-indigo-200",
    hover: "hover:border-indigo-500 hover:bg-indigo-100",
    title: "text-indigo-900",
  },
  {
    name: "Stock",
    to: "/sales/stock",
    image: "https://img.icons8.com/3d-fluency/94/open-box.png",
    bg: "bg-orange-50",
    border: "border-orange-200",
    hover: "hover:border-orange-500 hover:bg-orange-100",
    title: "text-orange-900",
  },
  {
    name: "Quotation",
    to: "/sales/quotation-entry",
    image: "https://img.icons8.com/3d-fluency/94/document.png",
    bg: "bg-fuchsia-50",
    border: "border-fuchsia-200",
    hover: "hover:border-fuchsia-500 hover:bg-fuchsia-100",
    title: "text-fuchsia-900",
  },
  {
    name: "Sales Invoice",
    to: "/sales/invoice",
    image: "https://img.icons8.com/3d-fluency/94/receipt.png",
    bg: "bg-cyan-50",
    border: "border-cyan-200",
    hover: "hover:border-cyan-500 hover:bg-cyan-100",
    title: "text-cyan-900",
  },
  {
    name: "Customer Due",
    to: "/sales/customer-due",
    image: "https://img.icons8.com/3d-fluency/94/wallet.png",
    bg: "bg-lime-50",
    border: "border-lime-200",
    hover: "hover:border-lime-500 hover:bg-lime-100",
    title: "text-lime-900",
  },
  {
    name: "Customer Ledger",
    to: "/sales/customer-ledger",
    image: "https://img.icons8.com/3d-fluency/94/books.png",
    bg: "bg-emerald-50",
    border: "border-emerald-200",
    hover: "hover:border-emerald-500 hover:bg-emerald-100",
    title: "text-emerald-900",
  },
  {
    name: "Customer List",
    to: "/sales/customer-list",
    image: "https://img.icons8.com/3d-fluency/94/contacts.png",
    bg: "bg-sky-50",
    border: "border-sky-200",
    hover: "hover:border-sky-500 hover:bg-sky-100",
    title: "text-sky-900",
  },
  {
    name: "Product List",
    to: "/sales/product-list",
    image: "https://img.icons8.com/3d-fluency/94/price-tag.png",
    bg: "bg-blue-50",
    border: "border-blue-200",
    hover: "hover:border-blue-500 hover:bg-blue-100",
    title: "text-blue-900",
  },
  {
    name: "Purchase Return",
    to: "/purchase/return",
    image: "https://img.icons8.com/3d-fluency/94/truck.png",
    bg: "bg-violet-50",
    border: "border-violet-200",
    hover: "hover:border-violet-500 hover:bg-violet-100",
    title: "text-violet-900",
  },
  {
    name: "Purchase Record",
    to: "/purchase/record",
    image: "https://img.icons8.com/3d-fluency/94/contract.png",
    bg: "bg-amber-50",
    border: "border-amber-200",
    hover: "hover:border-amber-500 hover:bg-amber-100",
    title: "text-amber-900",
  },
  {
    name: "Due Report",
    to: "/purchase/due-report",
    image: "https://img.icons8.com/3d-fluency/94/debt.png",
    bg: "bg-rose-50",
    border: "border-rose-200",
    hover: "hover:border-rose-500 hover:bg-rose-100",
    title: "text-rose-900",
  },
  {
    name: "Supplier List",
    to: "/purchase/supplier-list",
    image: "https://img.icons8.com/3d-fluency/94/delivery-scooter.png",
    bg: "bg-teal-50",
    border: "border-teal-200",
    hover: "hover:border-teal-500 hover:bg-teal-100",
    title: "text-teal-900",
  },
  {
    name: "Re-Order List",
    to: "/purchase/reorder-list",
    image: "https://img.icons8.com/3d-fluency/94/refresh.png",
    bg: "bg-indigo-50",
    border: "border-indigo-200",
    hover: "hover:border-indigo-500 hover:bg-indigo-100",
    title: "text-indigo-900",
  },
  {
    name: "Bank Trans",
    to: "/accounts/bank-transactions",
    image: "https://img.icons8.com/3d-fluency/94/bank.png",
    bg: "bg-orange-50",
    border: "border-orange-200",
    hover: "hover:border-orange-500 hover:bg-orange-100",
    title: "text-orange-900",
  },
  {
    name: "Balance Sheet",
    to: "/accounts/balance-sheet",
    image: "https://img.icons8.com/3d-fluency/94/scale.png",
    bg: "bg-fuchsia-50",
    border: "border-fuchsia-200",
    hover: "hover:border-fuchsia-500 hover:bg-fuchsia-100",
    title: "text-fuchsia-900",
  },
  {
    name: "Sales Invoice Rpt",
    to: "/reports/sales-invoice",
    image: "https://img.icons8.com/3d-fluency/94/line-chart.png",
    bg: "bg-cyan-50",
    border: "border-cyan-200",
    hover: "hover:border-cyan-500 hover:bg-cyan-100",
    title: "text-cyan-900",
  },
  {
    name: "Stock Report",
    to: "/reports/stock",
    image: "https://img.icons8.com/3d-fluency/94/package.png",
    bg: "bg-lime-50",
    border: "border-lime-200",
    hover: "hover:border-lime-500 hover:bg-lime-100",
    title: "text-lime-900",
  },
  {
    name: "Salary Payment",
    to: "/hr/salary-payment",
    image: "https://img.icons8.com/3d-fluency/94/money-transfer.png",
    bg: "bg-emerald-50",
    border: "border-emerald-200",
    hover: "hover:border-emerald-500 hover:bg-emerald-100",
    title: "text-emerald-900",
  },
  {
    name: "Employee List",
    to: "/hr/employee-list",
    image: "https://img.icons8.com/3d-fluency/94/people.png",
    bg: "bg-sky-50",
    border: "border-sky-200",
    hover: "hover:border-sky-500 hover:bg-sky-100",
    title: "text-sky-900",
  },
  {
    name: "Customer Payment",
    to: "/accounts/customer-payment",
    image: "https://img.icons8.com/3d-fluency/94/handshake.png",
    bg: "bg-blue-50",
    border: "border-blue-200",
    hover: "hover:border-blue-500 hover:bg-blue-100",
    title: "text-blue-900",
  },
  {
    name: "Supplier Payment",
    to: "/accounts/supplier-payment",
    image: "https://img.icons8.com/3d-fluency/94/coins.png",
    bg: "bg-violet-50",
    border: "border-violet-200",
    hover: "hover:border-violet-500 hover:bg-violet-100",
    title: "text-violet-900",
  },
  {
    name: "Bank Ledger",
    to: "/accounts/bank-ledger",
    image: "https://img.icons8.com/3d-fluency/94/atm.png",
    bg: "bg-amber-50",
    border: "border-amber-200",
    hover: "hover:border-amber-500 hover:bg-amber-100",
    title: "text-amber-900",
  },
  {
    name: "Cash Statement",
    to: "/reports/cash-statement",
    image: "https://img.icons8.com/3d-fluency/94/money.png",
    bg: "bg-rose-50",
    border: "border-rose-200",
    hover: "hover:border-rose-500 hover:bg-rose-100",
    title: "text-rose-900",
  },
  {
    name: "Expense Report",
    to: "/reports/expense-income-report",
    image: "https://img.icons8.com/3d-fluency/94/pie-chart.png",
    bg: "bg-teal-50",
    border: "border-teal-200",
    hover: "hover:border-teal-500 hover:bg-teal-100",
    title: "text-teal-900",
  },
  {
    name: "Customer Ledger Rpt",
    to: "/reports/customer-ledger",
    image: "https://img.icons8.com/3d-fluency/94/journal.png",
    bg: "bg-indigo-50",
    border: "border-indigo-200",
    hover: "hover:border-indigo-500 hover:bg-indigo-100",
    title: "text-indigo-900",
  },
  {
    name: "Product Entry",
    to: "/admin/product-entry",
    image: "https://img.icons8.com/3d-fluency/94/inbox.png",
    bg: "bg-orange-50",
    border: "border-orange-200",
    hover: "hover:border-orange-500 hover:bg-orange-100",
    title: "text-orange-900",
  },
  {
    name: "Damage Entry",
    to: "/admin/damage-entry",
    image: "https://img.icons8.com/3d-fluency/94/archive.png",
    bg: "bg-fuchsia-50",
    border: "border-fuchsia-200",
    hover: "hover:border-fuchsia-500 hover:bg-fuchsia-100",
    title: "text-fuchsia-900",
  },
  {
    name: "Company Profile",
    to: "/admin/company-profile",
    image: "https://img.icons8.com/3d-fluency/94/agreement.png",
    bg: "bg-cyan-50",
    border: "border-cyan-200",
    hover: "hover:border-cyan-500 hover:bg-cyan-100",
    title: "text-cyan-900",
  },
  {
    name: "Business Monitor",
    to: "/monitor",
    image: "https://img.icons8.com/3d-fluency/94/statistics.png",
    bg: "bg-lime-50",
    border: "border-lime-200",
    hover: "hover:border-lime-500 hover:bg-lime-100",
    title: "text-lime-900",
  },
];

const modules = [
  {
    name: "Sales Module",
    to: "/module/sales",
    image: "https://img.icons8.com/3d-fluency/120/shop.png",
    bg: "bg-gradient-to-b from-[#d1fae5] via-[#ecfdf5] to-[#a7f3d0]",
    border: "border-emerald-200",
    hover: "hover:border-emerald-500",
    title: "text-emerald-900",
    ring: "ring-emerald-100",
    pill: "bg-emerald-100 text-emerald-700 border-emerald-200",
  },
  {
    name: "Purchase Module",
    to: "/module/purchase",
    image: "https://img.icons8.com/3d-fluency/120/delivery-scooter.png",
    bg: "bg-gradient-to-b from-[#dbeafe] via-[#eff6ff] to-[#bfdbfe]",
    border: "border-blue-200",
    hover: "hover:border-blue-500",
    title: "text-blue-900",
    ring: "ring-blue-100",
    pill: "bg-blue-100 text-blue-700 border-blue-200",
  },
  {
    name: "Accounts Module",
    to: "/module/accounts",
    image: "https://img.icons8.com/3d-fluency/120/safe.png",
    bg: "bg-gradient-to-b from-[#ede9fe] via-[#f5f3ff] to-[#ddd6fe]",
    border: "border-violet-200",
    hover: "hover:border-violet-500",
    title: "text-violet-900",
    ring: "ring-violet-100",
    pill: "bg-violet-100 text-violet-700 border-violet-200",
  },
  {
    name: "HR & Payroll",
    to: "/module/hr",
    image: "https://img.icons8.com/3d-fluency/120/conference-call.png",
    bg: "bg-gradient-to-b from-[#fef3c7] via-[#fffbeb] to-[#fde68a]",
    border: "border-amber-200",
    hover: "hover:border-amber-500",
    title: "text-amber-900",
    ring: "ring-amber-100",
    pill: "bg-amber-100 text-amber-800 border-amber-200",
  },
  {
    name: "Reports Module",
    to: "/module/reports",
    image: "https://img.icons8.com/3d-fluency/120/combo-chart.png",
    bg: "bg-gradient-to-b from-[#ffe4e6] via-[#fff1f2] to-[#fecdd3]",
    border: "border-rose-200",
    hover: "hover:border-rose-500",
    title: "text-rose-900",
    ring: "ring-rose-100",
    pill: "bg-rose-100 text-rose-700 border-rose-200",
  },
  {
    name: "Administration",
    to: "/module/admin",
    image: "https://img.icons8.com/3d-fluency/120/administrative-tools.png",
    bg: "bg-gradient-to-b from-[#e2e8f0] via-[#f8fafc] to-[#cbd5e1]",
    border: "border-slate-300",
    hover: "hover:border-slate-600",
    title: "text-slate-900",
    ring: "ring-slate-100",
    pill: "bg-slate-100 text-slate-700 border-slate-200",
  },
];
</script>

<template>
  <div class="min-h-[calc(100vh-140px)] space-y-4">
    <div class="rounded-2xl border border-slate-200 bg-white/70 p-2 shadow-sm">
      <div class="grid grid-cols-3 gap-1.5 sm:grid-cols-4 md:grid-cols-6 lg:grid-cols-8 xl:grid-cols-12">
        <RouterLink
          v-for="s in shortcuts"
          :key="s.name"
          :to="s.to"
          class="group flex flex-col items-center justify-center gap-1 rounded-xl border px-1 py-2 text-center transition-all duration-150 hover:-translate-y-0.5 hover:shadow-md"
          :class="[s.bg, s.border, s.hover]"
        >
          <div class="flex h-9 w-9 items-center justify-center">
            <img :src="s.image" :alt="s.name" class="h-9 w-9 object-contain drop-shadow-sm transition-transform duration-150 group-hover:scale-110" loading="lazy" />
          </div>
          <p class="text-[10px] font-extrabold leading-tight" :class="s.title">{{ s.name }}</p>
        </RouterLink>
      </div>
    </div>

    <div class="flex items-center gap-3 py-1">
      <div class="h-px flex-1 bg-gradient-to-r from-transparent via-blue-300 to-violet-300"></div>
      <div class="inline-flex items-center gap-2 rounded-full border border-indigo-200 bg-white/90 px-4 py-1.5 shadow-sm">
        <span class="h-1.5 w-1.5 rounded-full bg-emerald-500"></span>
        <span class="text-[11px] font-extrabold uppercase tracking-[0.2em] text-indigo-700">Business Modules</span>
        <span class="h-1.5 w-1.5 rounded-full bg-rose-500"></span>
      </div>
      <div class="h-px flex-1 bg-gradient-to-r from-violet-300 via-rose-300 to-transparent"></div>
    </div>

    <div class="grid grid-cols-2 sm:grid-cols-3 xl:grid-cols-6 gap-3">
      <RouterLink
        v-for="m in modules"
        :key="m.name"
        :to="m.to"
        class="group relative flex min-h-[190px] flex-col items-center justify-center rounded-[26px] border-2 px-3 py-5 text-center shadow-[0_10px_24px_-16px_rgba(15,23,42,0.28)] transition-colors duration-150"
        :class="[m.bg, m.border, m.hover]"
      >
        <div class="flex h-[92px] w-[92px] items-center justify-center rounded-full bg-white/70 ring-4 shadow-inner" :class="m.ring">
          <img :src="m.image" :alt="m.name" class="h-[74px] w-[74px] object-contain drop-shadow-md" loading="lazy" />
        </div>

        <h2 class="mt-4 text-[16px] sm:text-[17px] font-extrabold tracking-tight leading-tight" :class="m.title">
          {{ m.name }}
        </h2>
      </RouterLink>
    </div>
  </div>
</template>
