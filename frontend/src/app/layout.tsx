import type { Metadata } from "next";
import { Plus_Jakarta_Sans, Rajdhani } from "next/font/google";
import "./globals.css";
import { CurrentUserProvider } from "@/contexts/CurrentUserContext";
import { AppRouterCacheProvider } from "@mui/material-nextjs/v16-appRouter";
import { TooltipProvider } from "@/components/ui/tooltip";

const plusJakartaSans  = Plus_Jakarta_Sans({
  variable: "--font-plus-jakarta-sans",
  subsets: ["latin"],
  weight: ["400", "500", "600", "700"]
});

const rajdhani = Rajdhani({
  variable: "--font-rajdhani",
  subsets: ["latin"],
  weight: ["300", "400", "500", "600", "700"]
});

export const metadata: Metadata = {
  title: "Lady Devils Hub",
  description: "Centralized platform for scheduling, attendance, tournaments, communication, and team coordination",
};

export default function RootLayout(
  { children }: Readonly<{ children: React.ReactNode }>) {
    
  return (
    <html
      lang="en"
      className={`${plusJakartaSans.variable} ${rajdhani.variable} h-full antialiased`}
    >
      <body className="h-screen flex scrollbar-thumb-muted-2 scrollbar-track-transparent overflow-hidden">
        <TooltipProvider>
          <CurrentUserProvider>
            <AppRouterCacheProvider>
                {children}
            </AppRouterCacheProvider>
          </CurrentUserProvider>
        </TooltipProvider>
      </body>
    </html>
  );
}
