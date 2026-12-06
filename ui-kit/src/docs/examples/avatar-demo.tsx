import { Avatar, AvatarFallback, AvatarImage } from "@/components/ui/avatar";
import barn from "@/assets/icon_nhom_chuongtrai.png";

export default function AvatarDemo() {
  return (
    <div className="flex flex-wrap items-center gap-4">
      <Avatar size="sm"><AvatarFallback>M</AvatarFallback></Avatar>
      <Avatar><AvatarFallback>Ox</AvatarFallback></Avatar>
      <Avatar size="lg"><AvatarFallback>Cat</AvatarFallback></Avatar>
      <Avatar size="lg"><AvatarImage src={barn} alt="Barn" className="object-contain p-1.5" /><AvatarFallback>B</AvatarFallback></Avatar>
    </div>
  );
}
