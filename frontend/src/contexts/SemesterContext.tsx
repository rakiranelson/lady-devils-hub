"use client";
import { createContext, useContext, useEffect, useState } from "react";
import api from "@/lib/api";


const SemesterContext = createContext<string | undefined>(undefined); 

export function SemesterProvider(
    { children }: { children: React.ReactNode }) {

    const [semester, setSemester] = useState<string>("") 

    const fetchSemester = async () => {
        try {
            const response = await api.get("/semesters/current");
            setSemester(response.data["semester"]);
        } catch(err) {
            console.error(err);
        }
    }

    useEffect(() => {
      fetchSemester()
    }, [])

    return (
        <SemesterContext.Provider value={semester}>
            { children }
        </SemesterContext.Provider>
    );
};

export function useSemester() {
    const context = useContext(SemesterContext)
    if (context  === undefined) {
      throw new Error("useSemester must be used within SemesterProvider");
    }
    return context;
}
