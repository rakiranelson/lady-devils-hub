"use client";
import { createContext, useContext, useState, useEffect } from "react";
import api from "@/lib/api";

type User = {
    id: number;
    isAdmin: boolean;
    isExec: boolean;
};

type UserContextType = {
    user: User | null;
    loading: boolean;
    refetchUser: () => Promise<void>;
};

const UserContext = createContext<UserContextType | undefined>(undefined); 

export function CurrentUserProvider(
{ children }: { children: React.ReactNode }) {

    const [user, setUser] = useState<User | null>(null);
    const [loading, setLoading] = useState<boolean>(true);

    const fetchUser = async () => {
        setLoading(true);

        try {
            const response = await api.get("/auth/me");
            setUser(response.data);
        } catch {
            setUser(null);
        } finally {
            setLoading(false);
        }
    };

    // initial fetch
    useEffect(() => {
        fetchUser();
    }, []);


    return (
        <UserContext.Provider value={{
            user: user,
            loading: loading,
            refetchUser: fetchUser
        }}>
            { children }
        </UserContext.Provider>
    );
};

export function useCurrentUser() {
    const context = useContext(UserContext);
    if (context  === undefined) {
        throw new Error("useCurrentUser must be used within CurrentUserProvider");
    }
    return context;
}
