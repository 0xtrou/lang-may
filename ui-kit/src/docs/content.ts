// Every documentation page, in sidebar order. Examples live in ./examples and are
// shown both rendered and as source (via Vite's ?raw), so code and preview never drift.
import type { ComponentType } from "react";

const exampleModules = import.meta.glob<{ default: ComponentType }>("./examples/*.tsx", { eager: true });
const exampleSources = import.meta.glob<string>("./examples/*.tsx", { eager: true, query: "?raw", import: "default" });
const uiSources = import.meta.glob<string>("../components/ui/*.tsx", { eager: true, query: "?raw", import: "default" });

export type Example = { id: string; title?: string; description?: string; Component: ComponentType; code: string };
export type Prop = { name: string; type: string; default?: string; description: string };
export type ComponentDoc = {
  slug: string;
  title: string;
  description: string;
  file: string; // components/ui/<file>.tsx
  extraFiles?: string[];
  dependencies: string[];
  radix?: string;
  examples: { id: string; title?: string; description?: string }[];
  usage: string;
  props?: Prop[];
  notes?: string[];
};

export function example(id: string, title?: string, description?: string): Example {
  const key = `./examples/${id}.tsx`;
  const mod = exampleModules[key];
  if (!mod) throw new Error(`missing example ${id}`);
  return { id, title, description, Component: mod.default, code: exampleSources[key].trim() };
}
export const uiSource = (file: string) => (uiSources[`../components/ui/${file}.tsx`] ?? "").trim();

export const components: ComponentDoc[] = [
  {
    slug: "button", title: "Button", file: "button", dependencies: ["radix-ui", "class-variance-authority"],
    description: "A chunky pressable block. It lifts on hover and sinks into its own wall when pressed.",
    examples: [
      { id: "button-demo" },
      { id: "button-states", title: "States", description: "Rest, hover, pressed, keyboard focus and disabled. Disabled turns flat and dashed, so it reads without colour." },
      { id: "button-sizes", title: "Sizes" },
      { id: "button-icon", title: "With a glyph" },
      { id: "button-loading", title: "Loading", description: "`loading` shows a spinner, sets aria-busy and blocks clicks." },
    ],
    usage: `import { Button } from "@/components/ui/button"\n\n<Button variant="reward">Claim reward</Button>`,
    props: [
      { name: "variant", type: '"default" | "secondary" | "success" | "reward" | "outline" | "ghost" | "destructive"', default: '"default"', description: "Face and wall colours, from the active palette." },
      { name: "size", type: '"default" | "sm" | "lg" | "icon" | "icon-sm"', default: '"default"', description: "Every size keeps a 44 px touch target or more." },
      { name: "loading", type: "boolean", default: "false", description: "Spinner, aria-busy, disabled while true." },
      { name: "asChild", type: "boolean", default: "false", description: "Render the child element (for example a link) with button styling." },
    ],
  },
  {
    slug: "input", title: "Input", file: "input", dependencies: [],
    description: "A text field carved into the surface: the opposite of a button, it sinks in.",
    examples: [
      { id: "input-demo" },
      { id: "input-label", title: "With label and hint" },
      { id: "input-states", title: "States", description: "Focus ring, invalid (shakes once, plus a written message), disabled." },
    ],
    usage: `import { Input } from "@/components/ui/input"\n\n<Input placeholder="Name your village…" />`,
    notes: ["Set aria-invalid=\"true\" for errors and always pair it with text; colour alone is never the only signal."],
  },
  {
    slug: "textarea", title: "Textarea", file: "textarea", dependencies: [],
    description: "Multi-line version of Input with the same sunken well.",
    examples: [{ id: "textarea-demo" }],
    usage: `import { Textarea } from "@/components/ui/textarea"\n\n<Textarea placeholder="Write a note…" />`,
  },
  {
    slug: "label", title: "Label", file: "label", dependencies: ["radix-ui"],
    description: "Accessible label that also lays out an inline control and its text.",
    examples: [{ id: "label-demo" }],
    usage: `import { Label } from "@/components/ui/label"\n\n<Label htmlFor="name">Village name</Label>`,
  },
  {
    slug: "checkbox", title: "Checkbox", file: "checkbox", extraFiles: ["glyphs"], dependencies: ["radix-ui"],
    description: "Ticks with a little jelly wobble and a stamped check mark.",
    examples: [{ id: "checkbox-demo" }],
    usage: `import { Checkbox } from "@/components/ui/checkbox"\n\n<Checkbox defaultChecked />`,
  },
  {
    slug: "switch", title: "Switch", file: "switch", dependencies: ["radix-ui"],
    description: "A marble that rolls along a sunken groove and squashes as it lands.",
    examples: [{ id: "switch-demo" }],
    usage: `import { Switch } from "@/components/ui/switch"\n\n<Switch defaultChecked />`,
  },
  {
    slug: "slider", title: "Slider", file: "slider", dependencies: ["radix-ui"],
    description: "Groove and marble thumbs. Supports one value or a range.",
    examples: [{ id: "slider-demo" }, { id: "slider-range", title: "Range and disabled" }],
    usage: `import { Slider } from "@/components/ui/slider"\n\n<Slider defaultValue={[60]} max={100} step={1} />`,
  },
  {
    slug: "card", title: "Card", file: "card", dependencies: [],
    description: "A thick paper board with a wall and a soft contact shadow.",
    examples: [
      { id: "card-demo" },
      { id: "card-interactive", title: "Interactive", description: "Add `lm-card--interactive` for cards that lift on hover and press down when chosen." },
    ],
    usage: `import { Card, CardHeader, CardTitle, CardDescription, CardContent, CardFooter } from "@/components/ui/card"`,
  },
  {
    slug: "tabs", title: "Tabs", file: "tabs", dependencies: ["radix-ui"],
    description: "A sunken tray with one raised tile that slides, with a bounce, to the active tab.",
    examples: [{ id: "tabs-demo" }, { id: "tabs-icons", title: "With icons", description: "On phones the icon stacks above the label and tabs share the width." }],
    usage: `import { Tabs, TabsList, TabsTrigger, TabsContent } from "@/components/ui/tabs"`,
  },
  {
    slug: "badge", title: "Badge", file: "badge", dependencies: ["radix-ui", "class-variance-authority"],
    description: "Small raised chips for status and counts.",
    examples: [{ id: "badge-demo" }, { id: "badge-bounce", title: "Bounce", description: "`bounce` makes a badge bob gently to draw the eye. Use one at a time." }],
    usage: `import { Badge } from "@/components/ui/badge"\n\n<Badge variant="success">Ripe</Badge>`,
    props: [
      { name: "variant", type: '"default" | "primary" | "secondary" | "success" | "info" | "accent" | "destructive" | "outline"', default: '"default"', description: "Default is the reward colour." },
      { name: "bounce", type: "boolean", default: "false", description: "Idle bobbing motion." },
    ],
  },
  {
    slug: "progress", title: "Progress", file: "progress", dependencies: ["radix-ui"],
    description: "A rounded tube that fills with a springy ease and rolling stripes. It glints when full.",
    examples: [{ id: "progress-demo" }, { id: "progress-tones", title: "Tones and sizes" }],
    usage: `import { Progress } from "@/components/ui/progress"\n\n<Progress value={64} tone="success" />`,
    props: [
      { name: "value", type: "number", description: "Current value, 0 to max." },
      { name: "tone", type: '"reward" | "success" | "primary"', default: '"reward"', description: "Fill colour." },
      { name: "size", type: '"default" | "sm"', default: '"default"', description: "Small is 14 px tall." },
    ],
  },
  {
    slug: "avatar", title: "Avatar", file: "avatar", dependencies: ["radix-ui"],
    description: "Round token with a wall. Tilts on hover.",
    examples: [{ id: "avatar-demo" }],
    usage: `import { Avatar, AvatarImage, AvatarFallback } from "@/components/ui/avatar"`,
    props: [{ name: "size", type: '"sm" | "default" | "lg"', default: '"default"', description: "36, 48 or 72 px." }],
  },
  {
    slug: "tooltip", title: "Tooltip", file: "tooltip", dependencies: ["radix-ui"],
    description: "A little hanging tag that swings into place.",
    examples: [{ id: "tooltip-demo" }],
    usage: `import { Tooltip, TooltipTrigger, TooltipContent, TooltipProvider } from "@/components/ui/tooltip"`,
  },
  {
    slug: "dialog", title: "Dialog", file: "dialog", extraFiles: ["glyphs"], dependencies: ["radix-ui"],
    description: "A framed board that bounces in over a warm dimmed backdrop, and drops away on close.",
    examples: [{ id: "dialog-demo" }, { id: "dialog-confirm", title: "Confirm a destructive action" }],
    usage: `import { Dialog, DialogTrigger, DialogContent, DialogHeader, DialogTitle, DialogDescription, DialogFooter, DialogClose } from "@/components/ui/dialog"`,
  },
  {
    slug: "toast", title: "Toast", file: "sonner", extraFiles: ["glyphs"], dependencies: ["sonner"],
    description: "Sonner, unstyled, wearing the kit's skin. Pops in; warnings use a rain cloud, never red.",
    examples: [{ id: "toast-demo" }, { id: "toast-static", title: "Static", description: "The same skin as plain markup." }],
    usage: `import { Toaster } from "@/components/ui/sonner"\nimport { toast } from "sonner"\n\n// once, near the root\n<Toaster />\n\ntoast.success("Rice harvested", { description: "+120 coins" })`,
  },
  {
    slug: "table", title: "Table", file: "table", extraFiles: ["glyphs"], dependencies: [],
    description: "A plain, semantic table on a board: grey sentence-case headers, no header band, no zebra rows, numbers right-aligned.",
    examples: [{ id: "table-demo" }],
    usage: `import { Table, TableHeader, TableBody, TableFooter, TableRow, TableHead, TableCell, TableCaption } from "@/components/ui/table"`,
    notes: ["For sorting, filtering, selection and paging use Data Table. Add `is-num` to numeric cells and their head."],
  },
  {
    slug: "data-table", title: "Data Table", file: "data-table", dependencies: ["@tanstack/react-table@^8.21.3"],
    description: "A full list screen on TanStack Table: frozen ID and action columns, sticky header, sort on every column, search and faceted filters, selection with bulk actions, paging, column choice, URL state and honest loading, empty and error states.",
    examples: [
      { id: "data-table-demo", description: "Click a row (or press Enter) to open it; the breadcrumb leads back. Sort, search, filters and page are written to the URL (`?plots.sort=yield.desc`), so a view can be shared." },
      { id: "data-table-states", title: "States", description: "Loading draws bars at the real cell sizes; empty and error keep the frame, say what happened and offer the next step." },
    ],
    usage: `import { DataTable, DataTableColumnHeader, IconAction, facetFilter } from "@/components/ui/data-table"

const columns: ColumnDef<Plot>[] = [
  { accessorKey: "id", size: 96, header: ({ column }) => <DataTableColumnHeader column={column} title="ID" /> },
  { accessorKey: "status", filterFn: facetFilter, header: ({ column }) => <DataTableColumnHeader column={column} title="Status" /> },
  { accessorKey: "yield", meta: { align: "end" }, header: ({ column }) => <DataTableColumnHeader column={column} title="Yield" /> },
  { id: "actions", size: 104, cell: ({ row }) => <IconAction label="Open" onClick={() => open(row.original)}><OpenGlyph /></IconAction> },
]

<DataTable
  label="Plots"
  columns={columns}
  data={plots}
  pin={{ left: ["id"], right: ["actions"] }}
  facets={[{ column: "status", title: "Status" }]}
  urlKey="plots"
  onRowClick={open}
  bulkActions={(rows, clear) => <IconAction label="Harvest selected" onClick={clear}><RiceGlyph /></IconAction>}
/>`,
    props: [
      { name: "label", type: "string", description: "Accessible name of the table; also used in the search label." },
      { name: "columns / data", type: "ColumnDef<T>[] / T[]", description: "TanStack Table v8 columns and rows. `meta: { title, align: \"end\", skeleton }` per column." },
      { name: "pin", type: "{ left?: string[]; right?: string[] }", description: "Columns frozen to the edges (ID/name left, actions right). The middle scrolls." },
      { name: "facets", type: "{ column; title; options? }[]", description: "One faceted filter per fixed-value column, with counts. Give the column `filterFn: facetFilter`." },
      { name: "bulkActions", type: "(rows, clear) => ReactNode", description: "Turns on selection; shown in a bar inside the board when rows are selected." },
      { name: "onRowClick", type: "(row: T) => void", description: "Opens the item. Clicks on controls inside the row are ignored; Enter works too." },
      { name: "urlKey", type: "string", description: "Mirror search, sort, filters, page and size in the query string under this prefix." },
      { name: "status", type: '"ready" | "loading" | "error"', default: '"ready"', description: "With `errorText`, `lastGood` and `onRetry` for errors; `empty` replaces the empty message." },
      { name: "pageSizes", type: "number[]", default: "[10, 20, 50]", description: "Choices in Rows per page; the first is the default." },
      { name: "maxHeight", type: "number | string", default: "560", description: "Height of the scrolling body; the header sticks inside it." },
    ],
    notes: [
      "Table rules this component follows: full width; ID or name frozen left and actions frozen right, only the middle scrolls (on narrow screens only the first left column stays frozen); sticky header; 12 px grey sentence-case headers with no band and no zebra rows; every column sorts, with the arrow on the active column only; search plus one faceted filter per fixed-value column, Reset and the row count; numbers and dates right-aligned; a row opens its detail screen, which has a breadcrumb back; sort and filters live in the URL; every action is an icon button with a tooltip and an accessible name; loading, empty and error states keep the frame.",
    ],
  },
  {
    slug: "sheet", title: "Sheet", file: "sheet", extraFiles: ["glyphs"], dependencies: ["radix-ui"],
    description: "A framed board that slides in from an edge with a springy settle. Use it for create and edit forms; the bottom sheet suits phones.",
    examples: [{ id: "sheet-demo" }, { id: "sheet-sides", title: "Sides" }],
    usage: `import { Sheet, SheetTrigger, SheetContent, SheetHeader, SheetTitle, SheetDescription, SheetFooter, SheetClose } from "@/components/ui/sheet"\n\n<SheetContent side="bottom">…</SheetContent>`,
    props: [{ name: "side", type: '"top" | "right" | "bottom" | "left"', default: '"right"', description: "Edge it slides from." }],
  },
  {
    slug: "select", title: "Select", file: "select", extraFiles: ["glyphs"], dependencies: ["radix-ui"],
    description: "A raised trigger that presses in while open, and a floating board of options. The highlighted option lifts.",
    examples: [{ id: "select-demo" }],
    usage: `import { Select, SelectTrigger, SelectValue, SelectContent, SelectItem } from "@/components/ui/select"`,
  },
  {
    slug: "dropdown-menu", title: "Dropdown Menu", file: "dropdown-menu", extraFiles: ["glyphs"], dependencies: ["radix-ui"],
    description: "Actions and options on a floating board: items, labels, separators, shortcuts, checkbox and radio items.",
    examples: [{ id: "dropdown-menu-demo" }],
    usage: `import { DropdownMenu, DropdownMenuTrigger, DropdownMenuContent, DropdownMenuItem } from "@/components/ui/dropdown-menu"`,
  },
  {
    slug: "popover", title: "Popover", file: "popover", dependencies: ["radix-ui"],
    description: "A small board that pops out of its trigger.",
    examples: [{ id: "popover-demo" }],
    usage: `import { Popover, PopoverTrigger, PopoverContent } from "@/components/ui/popover"`,
  },
  {
    slug: "accordion", title: "Accordion", file: "accordion", extraFiles: ["glyphs"], dependencies: ["radix-ui"],
    description: "Stacked boards; the open one unfolds and its chevron flips with a bounce.",
    examples: [{ id: "accordion-demo" }],
    usage: `import { Accordion, AccordionItem, AccordionTrigger, AccordionContent } from "@/components/ui/accordion"`,
  },
  {
    slug: "radio-group", title: "Radio Group", file: "radio-group", dependencies: ["radix-ui"],
    description: "Marbles dropped into sunken cups. Works as plain rows or as choice cards.",
    examples: [{ id: "radio-group-demo" }, { id: "radio-group-cards", title: "Choice cards", description: "Wrap each item in a `label.lm-radio-card`." }],
    usage: `import { RadioGroup, RadioGroupItem } from "@/components/ui/radio-group"`,
  },
  {
    slug: "toggle-group", title: "Toggle Group", file: "toggle-group", dependencies: ["radix-ui"],
    description: "A tray of keys: pressed keys stay pressed. Single or multiple choice, plus a standalone Toggle.",
    examples: [{ id: "toggle-group-demo" }],
    usage: `import { Toggle, ToggleGroup, ToggleGroupItem } from "@/components/ui/toggle-group"`,
  },
  {
    slug: "alert", title: "Alert", file: "alert", dependencies: ["class-variance-authority"],
    description: "An inline notice board with a glyph, a title and a line of detail.",
    examples: [{ id: "alert-demo" }],
    usage: `import { Alert, AlertTitle, AlertDescription } from "@/components/ui/alert"`,
    props: [{ name: "variant", type: '"default" | "success" | "info" | "destructive"', default: '"default"', description: "Tint and glyph colour." }],
  },
  {
    slug: "skeleton", title: "Skeleton", file: "skeleton", dependencies: [],
    description: "Sunken clay placeholders with a slow sheen. Size them like the real content so nothing jumps.",
    examples: [{ id: "skeleton-demo" }],
    usage: `import { Skeleton } from "@/components/ui/skeleton"\n\n<Skeleton className="h-5 w-40" />`,
  },
  {
    slug: "pagination", title: "Pagination", file: "pagination", extraFiles: ["glyphs"], dependencies: [],
    description: "Page links as small blocks; the current page is the raised primary one.",
    examples: [{ id: "pagination-demo" }],
    usage: `import { Pagination, PaginationContent, PaginationItem, PaginationLink, PaginationPrevious, PaginationNext, PaginationEllipsis } from "@/components/ui/pagination"`,
  },
  {
    slug: "breadcrumb", title: "Breadcrumb", file: "breadcrumb", extraFiles: ["glyphs"], dependencies: ["radix-ui"],
    description: "Where you are, and the way back. Used on detail screens opened from a table.",
    examples: [{ id: "data-table-demo", title: "In context", description: "Open any row to see the breadcrumb." }],
    usage: `import { Breadcrumb, BreadcrumbList, BreadcrumbItem, BreadcrumbLink, BreadcrumbPage, BreadcrumbSeparator } from "@/components/ui/breadcrumb"`,
  },
  {
    slug: "separator", title: "Separator", file: "separator", dependencies: ["radix-ui"],
    description: "A carved groove between groups, horizontal or vertical.",
    examples: [{ id: "separator-demo" }],
    usage: `import { Separator } from "@/components/ui/separator"`,
  },
];

export const blocks = [{ slug: "village-hud", title: "Village HUD", example: "block-village-hud" }];

export type Page = { slug: string; title: string; group: "Getting started" | "Components" | "Blocks" };
export const pages: Page[] = [
  { slug: "introduction", title: "Introduction", group: "Getting started" },
  { slug: "installation", title: "Installation", group: "Getting started" },
  { slug: "palettes", title: "Palettes", group: "Getting started" },
  { slug: "motion", title: "Motion", group: "Getting started" },
  { slug: "tokens", title: "Tokens", group: "Getting started" },
  { slug: "unity", title: "Unity UI Toolkit", group: "Getting started" },
  ...components.map((c) => ({ slug: c.slug, title: c.title, group: "Components" as const })),
  ...blocks.map((b) => ({ slug: b.slug, title: b.title, group: "Blocks" as const })),
];

/** Namespace for the shadcn CLI. The URL is set in components.json (see Installation). */
export const REGISTRY_NAMESPACE = "@langmay";
