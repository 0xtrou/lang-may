import { Tabs, TabsContent, TabsList, TabsTrigger } from "@/components/ui/tabs";
import fields from "@/assets/icon_nhom_ruong.png";
import trees from "@/assets/icon_nhom_caycoi.png";
import barn from "@/assets/icon_nhom_chuongtrai.png";
import tools from "@/assets/icon_nhom_maymoc.png";

const tabs = [
  { value: "fields", label: "Fields", icon: fields },
  { value: "trees", label: "Trees", icon: trees },
  { value: "barn", label: "Barn", icon: barn },
  { value: "tools", label: "Tools", icon: tools },
];

export default function TabsWithIcons() {
  return (
    <Tabs defaultValue="fields" className="w-full max-w-lg">
      <TabsList>
        {tabs.map((t) => (
          <TabsTrigger key={t.value} value={t.value}><img src={t.icon} alt="" />{t.label}</TabsTrigger>
        ))}
      </TabsList>
      {tabs.map((t) => (
        <TabsContent key={t.value} value={t.value} className="text-text-muted">{t.label}: 4 buildings available.</TabsContent>
      ))}
    </Tabs>
  );
}
