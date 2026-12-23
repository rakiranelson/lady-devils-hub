"use client";
import { useEffect } from "react";
import { useRouter } from "next/navigation";
import AppLayout from "@/app/(protected)/AppLayout"
import { SemesterProvider } from "@/contexts/SemesterContext"
import { SidebarContentProvider} from "@/contexts/SidebarContext";
import ModalProvider from "@/contexts/ModalContext";
import { useCurrentUser } from "@/contexts/CurrentUserContext";


export default function ProtectedLayout(
    { children, modal }: Readonly<{
        children: React.ReactNode;
        modal: React.ReactNode;
    }>) {

    const { user, loading } = useCurrentUser();
    const router = useRouter();

    useEffect(() => {
        if (!loading && !user) router.push("/login");
    }, [loading, user, router])

    if (loading || !user) return null; // or a spinner later

    return (
            <SidebarContentProvider>
              <ModalProvider>
                <SemesterProvider>
                    <AppLayout modal={modal}>
                      {children}
                    </AppLayout>
                </SemesterProvider>
              </ModalProvider>
            </SidebarContentProvider>

  );
}
