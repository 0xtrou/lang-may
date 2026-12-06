import * as React from "react";
import { Slider as SliderPrimitive } from "radix-ui";
import { cn } from "@/lib/utils";

function Slider({ className, defaultValue, value, min = 0, max = 100, ...props }: React.ComponentProps<typeof SliderPrimitive.Root>) {
  const values = React.useMemo(
    () => (Array.isArray(value) ? value : Array.isArray(defaultValue) ? defaultValue : [min, max]),
    [value, defaultValue, min, max],
  );
  return (
    <SliderPrimitive.Root
      data-slot="slider"
      defaultValue={defaultValue}
      value={value}
      min={min}
      max={max}
      className={cn("lm-slider", className)}
      {...props}
    >
      <SliderPrimitive.Track data-slot="slider-track" className="lm-slider__track">
        <SliderPrimitive.Range data-slot="slider-range" className="lm-slider__range" />
      </SliderPrimitive.Track>
      {values.map((_, i) => (
        <SliderPrimitive.Thumb data-slot="slider-thumb" key={i} className="lm-slider__thumb" />
      ))}
    </SliderPrimitive.Root>
  );
}

export { Slider };
