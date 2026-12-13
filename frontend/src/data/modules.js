export const iconImages = {
  sales: "https://img.icons8.com/3d-fluency/94/sales-performance.png",
  purchase: "https://img.icons8.com/3d-fluency/94/shopping-cart.png",
  package: "https://img.icons8.com/3d-fluency/94/package.png",
  accounts: "https://img.icons8.com/3d-fluency/94/money-bag.png",
  hr: "https://img.icons8.com/3d-fluency/94/people.png",
  reports: "https://img.icons8.com/3d-fluency/94/combo-chart.png",
  administration: "https://img.icons8.com/3d-fluency/94/administrative-tools.png",
  billing: "https://img.icons8.com/3d-fluency/94/bill.png",
  monitor: "https://img.icons8.com/3d-fluency/94/statistics.png",
  dashboard: "https://img.icons8.com/3d-fluency/94/combo-chart.png",
};

export const tilePalette = [
  { bg: "bg-emerald-50", border: "border-emerald-200", hover: "hover:border-emerald-500 hover:bg-emerald-100", title: "text-emerald-900" },
  { bg: "bg-sky-50", border: "border-sky-200", hover: "hover:border-sky-500 hover:bg-sky-100", title: "text-sky-900" },
  { bg: "bg-blue-50", border: "border-blue-200", hover: "hover:border-blue-500 hover:bg-blue-100", title: "text-blue-900" },
  { bg: "bg-violet-50", border: "border-violet-200", hover: "hover:border-violet-500 hover:bg-violet-100", title: "text-violet-900" },
  { bg: "bg-amber-50", border: "border-amber-200", hover: "hover:border-amber-500 hover:bg-amber-100", title: "text-amber-900" },
  { bg: "bg-rose-50", border: "border-rose-200", hover: "hover:border-rose-500 hover:bg-rose-100", title: "text-rose-900" },
  { bg: "bg-teal-50", border: "border-teal-200", hover: "hover:border-teal-500 hover:bg-teal-100", title: "text-teal-900" },
  { bg: "bg-indigo-50", border: "border-indigo-200", hover: "hover:border-indigo-500 hover:bg-indigo-100", title: "text-indigo-900" },
  { bg: "bg-orange-50", border: "border-orange-200", hover: "hover:border-orange-500 hover:bg-orange-100", title: "text-orange-900" },
  { bg: "bg-fuchsia-50", border: "border-fuchsia-200", hover: "hover:border-fuchsia-500 hover:bg-fuchsia-100", title: "text-fuchsia-900" },
  { bg: "bg-cyan-50", border: "border-cyan-200", hover: "hover:border-cyan-500 hover:bg-cyan-100", title: "text-cyan-900" },
  { bg: "bg-lime-50", border: "border-lime-200", hover: "hover:border-lime-500 hover:bg-lime-100", title: "text-lime-900" },
];

export const modules = [
  {
    id: "sales",
    title: "Sales Module",
    icon: "sales",
    image: "https://img.icons8.com/3d-fluency/120/shop.png",
    accent: "from-emerald-500 to-teal-600",
    headerCls: "bg-gradient-to-br from-emerald-50 to-teal-50 border-emerald-200",
    ring: "ring-emerald-200 text-emerald-700 bg-emerald-100",
  },
  {
    id: "purchase",
    title: "Purchase Module",
    icon: "purchase",
    image: "https://img.icons8.com/3d-fluency/120/delivery-scooter.png",
    accent: "from-blue-500 to-indigo-600",
    headerCls: "bg-gradient-to-br from-blue-50 to-indigo-50 border-blue-200",
    ring: "ring-blue-200 text-blue-700 bg-blue-100",
  },
  {
    id: "accounts",
    title: "Accounts Module",
    icon: "accounts",
    image: "https://img.icons8.com/3d-fluency/120/safe.png",
    accent: "from-violet-500 to-purple-600",
    headerCls: "bg-gradient-to-br from-violet-50 to-purple-50 border-violet-200",
    ring: "ring-violet-200 text-violet-700 bg-violet-100",
  },
  {
    id: "hr",
    title: "HR & Payroll",
    icon: "hr",
    image: "https://img.icons8.com/3d-fluency/120/conference-call.png",
    accent: "from-amber-400 to-orange-600",
    headerCls: "bg-gradient-to-br from-amber-50 to-orange-50 border-amber-200",
    ring: "ring-amber-200 text-amber-700 bg-amber-100",
  },
  {
    id: "reports",
    title: "Reports Module",
    icon: "reports",
    image: "https://img.icons8.com/3d-fluency/120/combo-chart.png",
    accent: "from-rose-500 to-pink-600",
    headerCls: "bg-gradient-to-br from-rose-50 to-pink-50 border-rose-200",
    ring: "ring-rose-200 text-rose-700 bg-rose-100",
  },
  {
    id: "admin",
    title: "Administration",
    icon: "administration",
    image: "https://img.icons8.com/3d-fluency/120/administrative-tools.png",
    accent: "from-slate-600 to-slate-800",
    headerCls: "bg-gradient-to-br from-slate-50 to-slate-100 border-slate-300",
    ring: "ring-slate-200 text-slate-700 bg-slate-200",
  },
];

export function getModule(id) {
  return modules.find((m) => m.id === id);
}
