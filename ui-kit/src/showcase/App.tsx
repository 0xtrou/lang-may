import { useState } from "react";
import { toast } from "sonner";
import tokens from "@/tokens/tokens.json";
import { Button } from "@/components/ui/button";
import { Input, Textarea } from "@/components/ui/input";
import { Label } from "@/components/ui/label";
import { Checkbox } from "@/components/ui/checkbox";
import { Card, CardAction, CardContent, CardDescription, CardFooter, CardHeader, CardTitle } from "@/components/ui/card";
import { Badge } from "@/components/ui/badge";
import { Progress } from "@/components/ui/progress";
import { Switch } from "@/components/ui/switch";
import { Slider } from "@/components/ui/slider";
import { Tabs, TabsContent, TabsList, TabsTrigger } from "@/components/ui/tabs";
import { Avatar, AvatarFallback } from "@/components/ui/avatar";
import { Tooltip, TooltipContent, TooltipProvider, TooltipTrigger } from "@/components/ui/tooltip";
import {
  Dialog, DialogClose, DialogContent, DialogDescription, DialogFooter, DialogHeader, DialogTitle, DialogTrigger,
} from "@/components/ui/dialog";
import { Toaster } from "@/components/ui/sonner";
import { CheckGlyph, PlusGlyph, SearchGlyph, ChevronGlyph, CloseGlyph, InfoGlyph, RainGlyph, RiceGlyph } from "@/components/ui/glyphs";

const img = (name: string) => `${import.meta.env.BASE_URL}img/${name}`;

function Section({ id, title, note, children }: { id: string; title: string; note?: string; children: React.ReactNode }) {
  return (
    <section id={id} className="lm-card min-w-0">
      <header className="grid gap-1">
        <h2 className="lm-card__title">{title}</h2>
        {note && <p className="lm-card__description">{note}</p>}
      </header>
      {children}
    </section>
  );
}

function StateLabel({ children }: { children: React.ReactNode }) {
  return <span className="block text-xs text-ink-soft mb-1">{children}</span>;
}

const swatches = Object.entries(tokens.color) as [string, { value: string; note?: string }][];

export function App() {
  const [volume, setVolume] = useState([60]);
  const [music, setMusic] = useState(true);
  const [name, setName] = useState("Làng Mây");

  return (
    <TooltipProvider>
      <Toaster />
      <div className="min-h-dvh" style={{ background: "linear-gradient(var(--lm-color-troi) 0, var(--lm-color-paper) 320px)" }}>
        <main className="mx-auto max-w-6xl px-4 pb-16 pt-8 sm:px-6">
          <header className="mb-8 flex flex-wrap items-end gap-x-6 gap-y-3">
            <div className="grid gap-1">
              <p className="m-0 text-sm text-ink-soft">UI kit v0.1 · shadcn/ui + Radix · cozy-3d</p>
              <h1 className="m-0 text-[44px] leading-[1.15]" style={{ fontWeight: 100 }}>Làng Mây</h1>
              <p className="m-0 max-w-xl text-ink-soft">
                Thành phần cơ bản. Khối "đúc" bo tròn, viền nâu gỗ, bóng cứng đổ xuống như nút đồ chơi bấm được.
              </p>
            </div>
            <nav className="flex flex-wrap gap-2" aria-label="Mục">
              {["button", "input", "chon", "card", "tabs", "hien-thi", "lop-noi", "mau"].map((id) => (
                <a key={id} href={`#${id}`} className="lm-badge lm-badge--outline no-underline">#{id}</a>
              ))}
            </nav>
          </header>

          <div className="grid gap-6 lg:grid-cols-2">
            {/* ---------- Button ---------- */}
            <Section id="button" title="Button" note="primary (ngói), secondary (vôi), success (lúa), reward (thóc), outline, ghost, destructive (sơn son). Hàng dưới ép trạng thái để so.">
              <div className="flex flex-wrap gap-3">
                <Button>Thu hoạch</Button>
                <Button variant="secondary">Để sau</Button>
                <Button variant="success"><CheckGlyph />Xong</Button>
                <Button variant="reward">Nhận thưởng</Button>
                <Button variant="outline">Xem thêm</Button>
                <Button variant="ghost">Bỏ qua</Button>
                <Button variant="destructive">Phá bỏ</Button>
              </div>
              <div className="grid grid-cols-2 gap-x-3 gap-y-2 sm:grid-cols-5">
                {(["normal", "hover", "active", "focus", "disabled"] as const).map((s) => (
                  <div key={s}>
                    <StateLabel>{{ normal: "thường", hover: "hover", active: "đang bấm", focus: "focus phím", disabled: "tắt" }[s]}</StateLabel>
                    <Button
                      className="w-full"
                      demo={s === "normal" || s === "disabled" ? undefined : s}
                      disabled={s === "disabled"}
                    >
                      Gặt lúa
                    </Button>
                  </div>
                ))}
              </div>
              <div className="grid grid-cols-2 gap-x-3 gap-y-2 sm:grid-cols-5">
                {(["normal", "hover", "active", "focus", "disabled"] as const).map((s) => (
                  <div key={s}>
                    <Button
                      variant="secondary"
                      className="w-full"
                      demo={s === "normal" || s === "disabled" ? undefined : s}
                      disabled={s === "disabled"}
                    >
                      Đổi đồ
                    </Button>
                  </div>
                ))}
              </div>
              <div className="flex flex-wrap items-start gap-3">
                <Button size="sm">Nhỏ</Button>
                <Button>Vừa</Button>
                <Button size="lg">Lớn</Button>
                <Button size="icon" variant="outline" aria-label="Thêm"><PlusGlyph /></Button>
                <Button size="icon" variant="reward" aria-label="Tìm"><SearchGlyph /></Button>
                <Button size="icon-sm" variant="secondary" aria-label="Tiếp"><ChevronGlyph /></Button>
              </div>
            </Section>

            {/* ---------- Input ---------- */}
            <Section id="input" title="Input · Textarea · Label" note="Ô nhập lõm xuống (ngược với nút nổi lên). Viền 3 px nâu gỗ; focus có vòng xanh; lỗi dùng sơn son kèm chữ, không chỉ màu.">
              <div className="grid gap-4 sm:grid-cols-2">
                <div className="grid content-start gap-2">
                  <Label htmlFor="ten-lang">Tên làng</Label>
                  <Input id="ten-lang" value={name} onChange={(e) => setName(e.target.value)} />
                  <span className="lm-hint">Tối đa 20 chữ, có dấu thoải mái.</span>
                </div>
                <div className="grid content-start gap-2">
                  <Label htmlFor="tim">Tìm bạn</Label>
                  <Input id="tim" placeholder="Nhập tên hoặc mã làng…" />
                </div>
                <div className="grid content-start gap-2">
                  <Label htmlFor="focus">Focus (ép trạng thái)</Label>
                  <Input id="focus" demo="focus" defaultValue="Xóm Đình" />
                </div>
                <div className="grid content-start gap-2">
                  <Label htmlFor="loi">Lỗi</Label>
                  <Input id="loi" aria-invalid="true" defaultValue="Ổ rơm ### 1" aria-describedby="loi-hint" />
                  <span id="loi-hint" className="lm-hint lm-hint--error">Tên không được có ký tự #.</span>
                </div>
                <div className="grid content-start gap-2">
                  <Label htmlFor="tat">Tắt</Label>
                  <Input id="tat" disabled defaultValue="Chưa mở ô này" />
                </div>
                <div className="grid content-start gap-2">
                  <Label htmlFor="so">Số lượng</Label>
                  <Input id="so" type="number" inputMode="numeric" defaultValue={12} />
                </div>
                <div className="grid gap-2 sm:col-span-2">
                  <Label htmlFor="loi-nhan">Lời nhắn cho hàng xóm</Label>
                  <Textarea id="loi-nhan" placeholder="Sang nhà tôi uống nước chè nhé!" />
                </div>
              </div>
            </Section>

            {/* ---------- Checkbox, Switch, Slider ---------- */}
            <Section id="chon" title="Checkbox · Switch · Slider" note="Switch và núm slider là khối tròn nổi trên rãnh lõm.">
              <div className="grid gap-4">
                <div className="flex flex-wrap items-center gap-x-6 gap-y-3">
                  <Label className="cursor-pointer"><Checkbox defaultChecked /> Nhắc khi lúa chín</Label>
                  <Label className="cursor-pointer"><Checkbox /> Cho hàng xóm tưới hộ</Label>
                  <Label><Checkbox disabled /> Tắt</Label>
                </div>
                <div className="flex flex-wrap items-center gap-x-6 gap-y-3">
                  <Label className="cursor-pointer"><Switch checked={music} onCheckedChange={setMusic} /> Nhạc nền {music ? "bật" : "tắt"}</Label>
                  <Label className="cursor-pointer"><Switch /> Rung</Label>
                  <Label><Switch disabled defaultChecked /> Tắt</Label>
                </div>
                <div className="grid gap-1">
                  <div className="flex justify-between"><Label>Âm lượng</Label><span className="text-sm text-ink-soft">{volume[0]}%</span></div>
                  <Slider value={volume} onValueChange={setVolume} max={100} step={1} aria-label="Âm lượng" />
                </div>
                <div className="grid gap-1">
                  <Label>Khoảng giá (hai núm)</Label>
                  <Slider defaultValue={[20, 70]} max={100} step={5} aria-label="Khoảng giá" />
                </div>
                <div className="grid gap-1">
                  <Label>Tắt</Label>
                  <Slider defaultValue={[40]} disabled aria-label="Tắt" />
                </div>
              </div>
            </Section>

            {/* ---------- Card ---------- */}
            <Section id="card" title="Card" note="Tấm bảng giấy dày 7 px, viền gỗ, bóng tiếp đất mềm.">
              <Card>
                <CardHeader>
                  <CardTitle>Ruộng lúa · cấp 2</CardTitle>
                  <CardDescription>Lúa đang trổ đòng, còn 12 phút nữa thì gặt được.</CardDescription>
                  <CardAction><Badge variant="lua">Đang lớn</Badge></CardAction>
                </CardHeader>
                <CardContent className="grid content-start gap-2">
                  <Progress value={64} tone="lua" aria-label="Tiến độ" />
                  <div className="flex items-center gap-2 text-sm text-ink-soft">
                    <img src={img("icon_tien.png")} alt="" className="h-5" /> +120 mỗi vụ
                    <img src={img("icon_exp.png")} alt="" className="ml-2 h-5" /> +8 exp
                  </div>
                </CardContent>
                <CardFooter>
                  <Button variant="secondary" size="sm">Bón phân</Button>
                  <Button size="sm">Nâng cấp</Button>
                </CardFooter>
              </Card>
            </Section>

            {/* ---------- Tabs ---------- */}
            <Section id="tabs" title="Tabs" note="Khay lõm, tab đang chọn nổi lên. Icon nhóm vẽ tay từ concept M1a.">
              <Tabs defaultValue="ruong">
                <TabsList>
                  <TabsTrigger value="ruong"><img src={img("icon_nhom_ruong.png")} alt="" />Ruộng</TabsTrigger>
                  <TabsTrigger value="caycoi"><img src={img("icon_nhom_caycoi.png")} alt="" />Cây cối</TabsTrigger>
                  <TabsTrigger value="chuong"><img src={img("icon_nhom_chuongtrai.png")} alt="" />Chuồng trại</TabsTrigger>
                  <TabsTrigger value="may"><img src={img("icon_nhom_maymoc.png")} alt="" />Máy móc</TabsTrigger>
                </TabsList>
                <TabsContent value="ruong" className="text-ink-soft">Ruộng lúa, ruộng màu: trồng, chờ, gặt.</TabsContent>
                <TabsContent value="caycoi" className="text-ink-soft">Vườn chuối, giàn mướp.</TabsContent>
                <TabsContent value="chuong" className="text-ink-soft">Chuồng gà, ao cá.</TabsContent>
                <TabsContent value="may" className="text-ink-soft">Máy tuốt đạp chân, cối xay thóc.</TabsContent>
              </Tabs>
            </Section>

            {/* ---------- Badge, Progress, Avatar ---------- */}
            <Section id="hien-thi" title="Badge · Progress · Avatar" note="Hiển thị trạng thái. Không có thông tin nào chỉ dựa vào màu: luôn kèm chữ hoặc icon.">
              <div className="flex flex-wrap gap-2">
                <Badge variant="outline"><img src={img("icon_exp.png")} alt="" />Cấp 7</Badge>
                <Badge>Thưởng</Badge>
                <Badge variant="ngoi">Mới</Badge>
                <Badge variant="lua">Chín rồi</Badge>
                <Badge variant="troi">Nắng</Badge>
                <Badge variant="mua">Sắp mưa</Badge>
                <Badge variant="wood">Bác Sửu</Badge>
                <Badge variant="outline">Ô số 4</Badge>
              </div>
              <div className="grid gap-3">
                <div className="grid gap-1"><span className="text-sm">Exp · 35%</span><Progress value={35} aria-label="Exp" /></div>
                <div className="grid gap-1"><span className="text-sm">Lúa lớn · 80%</span><Progress value={80} tone="lua" aria-label="Lúa" /></div>
                <div className="grid gap-1"><span className="text-sm">Xây nhà · 12% (nhỏ)</span><Progress value={12} tone="ngoi" size="sm" aria-label="Xây" /></div>
              </div>
              <div className="flex flex-wrap items-center gap-3">
                <Avatar size="sm"><AvatarFallback>M</AvatarFallback></Avatar>
                <Avatar><AvatarFallback>Sửu</AvatarFallback></Avatar>
                <Avatar size="lg"><AvatarFallback>Mão</AvatarFallback></Avatar>
                <Avatar size="lg" className="bg-troi"><img src={img("icon_nhom_chuongtrai.png")} alt="Chuồng trại" style={{ objectFit: "contain", padding: 6 }} /></Avatar>
              </div>
            </Section>

            {/* ---------- Overlays ---------- */}
            <Section id="lop-noi" title="Tooltip · Dialog · Toast" note="Tooltip dáng thẻ gỗ treo (nền nâu gỗ, chữ ngà). Dialog khung gỗ dày. Toast cảnh báo dùng mây mưa, không dùng đỏ.">
              <div className="flex flex-wrap gap-3">
                <Tooltip>
                  <TooltipTrigger asChild><Button variant="outline">Rê vào đây</Button></TooltipTrigger>
                  <TooltipContent>Giếng khơi: múc nước tưới ruộng</TooltipContent>
                </Tooltip>
                <Tooltip>
                  <TooltipTrigger asChild><Button variant="secondary" size="icon" aria-label="Tiền"><img src={img("icon_tien.png")} alt="" className="!w-7 !h-auto" /></Button></TooltipTrigger>
                  <TooltipContent side="bottom">Tiền: bán nông sản mà có</TooltipContent>
                </Tooltip>
                <div className="lm-tooltip self-center" style={{ animation: "none" }}>Tooltip (xem tĩnh)</div>
              </div>
              <div className="flex flex-wrap gap-3 pt-6">
                <Dialog>
                  <DialogTrigger asChild><Button>Mở hộp thoại</Button></DialogTrigger>
                  <DialogContent>
                    <DialogHeader>
                      <DialogTitle>Phá bỏ chuồng gà?</DialogTitle>
                      <DialogDescription>Ô đất sẽ trống lại. Gà được chuyển sang ao cá của bạn, không mất con nào.</DialogDescription>
                    </DialogHeader>
                    <div className="grid content-start gap-2">
                      <Label htmlFor="xn">Gõ "đồng ý" để xác nhận</Label>
                      <Input id="xn" placeholder="đồng ý" />
                    </div>
                    <DialogFooter>
                      <DialogClose asChild><Button variant="secondary">Thôi, giữ lại</Button></DialogClose>
                      <DialogClose asChild><Button variant="destructive">Phá bỏ</Button></DialogClose>
                    </DialogFooter>
                  </DialogContent>
                </Dialog>
                <Button variant="success" onClick={() => toast.success("Gặt xong ruộng lúa", { description: "+120 tiền, +8 exp" })}>Toast xong</Button>
                <Button variant="secondary" onClick={() => toast.warning("Trời sắp mưa", { description: "Cất thóc đang phơi ngoài sân nhé!" })}>Toast mưa</Button>
                <Button variant="outline" onClick={() => toast("Bác Sửu ghé thăm", { description: "Bác để lại một rổ khoai." })}>Toast thường</Button>
                <Button variant="destructive" onClick={() => toast.error("Mất điện rồi!", { description: "Máy tuốt nghỉ một lát, thắp đèn dầu thôi." })}>Toast lỗi</Button>
              </div>
              <StateLabel>Xem tĩnh (không cần bấm)</StateLabel>
              <div className="grid gap-3">
                {([
                  ["lm-toast--success", <RiceGlyph style={{ color: "var(--lm-color-lua-face)" }} />, "Gặt xong ruộng lúa", "+120 tiền, +8 exp"],
                  ["lm-toast--warning", <RainGlyph style={{ color: "var(--lm-color-mua)" }} />, "Trời sắp mưa", "Cất thóc đang phơi ngoài sân nhé!"],
                  ["", <InfoGlyph style={{ color: "var(--lm-color-wood)" }} />, "Bác Sửu ghé thăm", "Bác để lại một rổ khoai."],
                ] as const).map(([cls, icon, t, d]) => (
                  <div key={t} className={`lm-toast w-full ${cls}`}>
                    <span className="size-8 shrink-0 [&>svg]:size-full">{icon}</span>
                    <div className="grid"><span className="text-base">{t}</span><span className="text-ink-soft">{d}</span></div>
                  </div>
                ))}
              </div>
              <div className="lm-dialog" style={{ position: "relative", left: 0, top: 0, transform: "none", animation: "none", width: "100%", zIndex: 0 }}>
                <div className="grid gap-2 pr-12">
                  <h3 className="lm-dialog__title">Phá bỏ chuồng gà?</h3>
                  <p className="lm-dialog__description">Ô đất sẽ trống lại. Gà được chuyển sang ao cá, không mất con nào.</p>
                </div>
                <Button variant="outline" size="icon-sm" className="lm-dialog__close" aria-label="Đóng"><CloseGlyph /></Button>
                <div className="flex flex-col-reverse gap-3 sm:flex-row sm:justify-end">
                  <Button variant="secondary">Thôi, giữ lại</Button>
                  <Button variant="destructive">Phá bỏ</Button>
                </div>
              </div>
            </Section>

            {/* ---------- Tokens ---------- */}
            <Section id="mau" title="Màu & chữ" note="Từ src/tokens/tokens.json. Hex art bible §4; (ui-kit) là màu bổ sung cho bóng và tương phản.">
              <div className="grid grid-cols-3 gap-2 sm:grid-cols-4">
                {swatches.map(([k, v]) => (
                  <div key={k} className="grid gap-1">
                    <div className="h-10 rounded-md border-2 border-wood" style={{ background: v.value }} />
                    <span className="text-xs leading-tight">{k}<br /><span className="text-ink-soft">{v.value}</span></span>
                  </div>
                ))}
              </div>
              <div className="grid gap-1 rounded-lg border-2 border-dashed border-wood-light p-3">
                <p className="m-0 text-[32px] leading-tight" style={{ fontWeight: 100 }}>Mùa gặt đã về</p>
                <p className="m-0 text-xl">Ổ rơm, cối xay, giếng khơi, lũy tre</p>
                <p className="m-0">ẮẰẲẴẶ ẤẦẨẪẬ ỐỒỔỖỘ ỚỜỞỠỢ ỨỪỬỮỰ Đ đ</p>
                <p className="m-0 text-sm text-ink-soft">ăắằẳẵặ âấầẩẫậ êếềểễệ ôốồổỗộ ơớờởỡợ ưứừửữự ýỳỷỹỵ · 14 px</p>
                <p className="m-0 text-xs text-ink-soft">Be Vietnam Pro Regular 400 và Thin 100 (chỉ ≥ 24 px). 12 px là mức tối thiểu.</p>
              </div>
            </Section>
          </div>
        </main>
      </div>
    </TooltipProvider>
  );
}
