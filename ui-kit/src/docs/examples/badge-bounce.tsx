import { Badge } from "@/components/ui/badge";
import coin from "@/assets/icon_tien.png";

export default function BadgeBounce() {
  return (
    <Badge bounce variant="outline">
      <img src={coin} alt="" /> +120
    </Badge>
  );
}
