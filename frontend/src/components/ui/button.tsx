import * as React from "react"
import { cn } from "../../utils"

export interface ButtonProps
  extends React.ButtonHTMLAttributes<HTMLButtonElement> {
  variant?: "default" | "destructive" | "outline" | "secondary" | "ghost" | "link"
  size?: "default" | "sm" | "lg" | "icon"
}

const Button = React.forwardRef<HTMLButtonElement, ButtonProps>(
  ({ className, variant = "default", size = "default", ...props }, ref) => {
    return (
      <button
        ref={ref}
        className={cn(
          "inline-flex items-center justify-center whitespace-nowrap rounded-md text-sm font-medium transition-colors focus-visible:outline-none focus-visible:ring-1 focus-visible:ring-ring disabled:pointer-events-none disabled:opacity-50",
          variant === "default" && "bg-indigo-600 text-white shadow hover:bg-indigo-700",
          variant === "outline" && "border border-zinc-700 bg-transparent shadow-sm hover:bg-zinc-800",
          variant === "secondary" && "bg-zinc-800 text-zinc-100 shadow-sm hover:bg-zinc-700",
          variant === "ghost" && "hover:bg-zinc-800 hover:text-zinc-100",
          size === "default" && "h-9 px-4 py-2",
          size === "sm" && "h-8 rounded-md px-3 text-xs",
          size === "lg" && "h-10 rounded-md px-8",
          className
        )}
        {...props}
      />
    )
  }
)
Button.displayName = "Button"

export { Button }
