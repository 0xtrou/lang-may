import * as React from "react";
import { cn } from "@/lib/utils";

function Input({ className, type, demo, ...props }: React.ComponentProps<"input"> & { demo?: "focus" }) {
  return (
    <input type={type} data-slot="input" data-demo={demo} className={cn("lm-input", className)} {...props} />
  );
}

function Textarea({ className, ...props }: React.ComponentProps<"textarea">) {
  return <textarea data-slot="textarea" className={cn("lm-input", className)} {...props} />;
}

export { Input, Textarea };
