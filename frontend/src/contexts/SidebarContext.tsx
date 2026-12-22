"use client";
import { createContext, useContext, useState, useEffect } from "react";
import { useCurrentUser } from "@/contexts/CurrentUserContext";
import api from "@/lib/api";

type SidebarInfo = {
    name: string;
    profile: {
        initials: string;
        size: number;
    }
    navItems: {
      label: string;
      href: string;
    }[];
    refetchName: () => Promise<void>;
};

const SidebarContext = createContext<SidebarInfo | undefined>(undefined); 

type MobileSidebarInfo= {
    isOpen: boolean;
    openSidebar: () => void;
    closeSidebar: () => void;
};

const MobileSidebarContext = createContext<MobileSidebarInfo | undefined>(undefined);

export function SidebarContentProvider(
{ children }: { children: React.ReactNode }) {

  
  const { user } = useCurrentUser();
  const [userName, setUserName] = useState<string>("");
  const [userInitials, setUserInitials] = useState<string>("");

  const [sidebarOpen, setSidebarOpen] = useState(false);

    const navItemsList = [
      { label: "Events", href: "/events"},
      { label: "Playbook", href: "/playbook"},
      { label: "Roster", href: "/roster"},
      { label: "Resources", href: "/resources"},
      { label: "Feedback", href: "/feedback"}
    ]

    if (user?.isExec) {
      navItemsList.unshift(
        { label: "Exec Tools", href: "/executive-tools"}
      )
    }
    if (user?.isAdmin) {
      navItemsList.unshift(
        { label: "Admin Settings", href: "/admin"}
      )
    }

    const fetchName = async () => {
      try {
        const response = await api.get("/users/get-name");
        setUserName(response.data["name"]);
        setUserInitials(response.data["initials"]);
      } catch(err) {
        console.error(err);
      }
    }

    useEffect(() => {
      fetchName()
    }, [])

    const sidebar = {
        name: userName,
        profile: { initials: userInitials, size: 50 },
        navItems: navItemsList,
        refetchName: fetchName,
      }
      
    return (
        <SidebarContext.Provider value={sidebar}>
            <MobileSidebarContext.Provider value={{    
                isOpen: sidebarOpen,
                openSidebar: () => setSidebarOpen(true),
                closeSidebar: () => setSidebarOpen(false)
            }}>
                { children }
            </MobileSidebarContext.Provider>
        </SidebarContext.Provider>
    );
};

export function useSidebarContext() {
  const context = useContext(SidebarContext);
  if (context  === undefined) {
      throw new Error("useSidebarContext must be used within SidebarContentProvider");
  }
  return context;
}

export function useMobileSidebarContext() {
  const context = useContext(MobileSidebarContext);
  if (context  === undefined) {
      throw new Error("useMobileSidebarContext must be used within SidebarContentProvider");
  }
  return context;
}
