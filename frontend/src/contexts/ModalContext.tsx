"use client";

import { createContext, useContext } from "react";
import { useSelectedLayoutSegment } from "next/navigation";

const ModalContext = createContext<boolean | undefined>(undefined);

export default function ModalProvider(
    { children }: { children: React.ReactNode }) {
    
    const modalSegments = useSelectedLayoutSegment("modal");
    console.log("modalSegments:", modalSegments);
    const isModal = modalSegments != null && modalSegments.length > 0 && modalSegments[0] !== "__DEFAULT__";

    return (
        <ModalContext.Provider value={isModal}>
            { children }
        </ModalContext.Provider>
    );
};

export function useModal() {
    const context = useContext(ModalContext);
    if (context === undefined) {
        throw new Error("useModal must be used within ModalProvider");
    }
    return context;
}