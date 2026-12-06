import { Button } from "@/components/ui/button";
import { Sheet, SheetContent, SheetDescription, SheetHeader, SheetTitle, SheetTrigger } from "@/components/ui/sheet";
import { ToggleGroup, ToggleGroupItem } from "@/components/ui/toggle-group";
import fields from "@/assets/icon_nhom_ruong.png";
import trees from "@/assets/icon_nhom_caycoi.png";
import barn from "@/assets/icon_nhom_chuongtrai.png";
import tools from "@/assets/icon_nhom_maymoc.png";

const sides = ["top", "right", "bottom", "left"] as const;

export default function SheetSides() {
  return (
    <div className="flex flex-wrap justify-center gap-3">
      {sides.map((side) => (
        <Sheet key={side}>
          <SheetTrigger asChild><Button variant={side === "bottom" ? "reward" : "secondary"} className="capitalize">{side}</Button></SheetTrigger>
          <SheetContent side={side}>
            <SheetHeader>
              <SheetTitle>{side === "bottom" ? "Build" : `From the ${side}`}</SheetTitle>
              <SheetDescription>{side === "bottom" ? "A bottom sheet suits phones: thumbs reach it." : "Sheets keep the page visible behind them."}</SheetDescription>
            </SheetHeader>
            <ToggleGroup type="single" defaultValue="fields" aria-label="Category">
              <ToggleGroupItem value="fields"><img src={fields} alt="" />Fields</ToggleGroupItem>
              <ToggleGroupItem value="trees"><img src={trees} alt="" />Trees</ToggleGroupItem>
              <ToggleGroupItem value="barn"><img src={barn} alt="" />Barn</ToggleGroupItem>
              <ToggleGroupItem value="tools"><img src={tools} alt="" />Tools</ToggleGroupItem>
            </ToggleGroup>
          </SheetContent>
        </Sheet>
      ))}
    </div>
  );
}
