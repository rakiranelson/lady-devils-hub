"use client";
import { useState } from "react";
import LadyDevilsLogo from "@/assets/LadyDevilsVectorFinal.svg";
import AlertIcon from "@/assets/icons/alert.svg";
import api from "@/lib/api";

export default function Login() {

    const [dukeButtonSelect, setDukeButtonSelect] = useState<boolean>(false);

    const handleLogin = async () => {
        setDukeButtonSelect(true);
        window.location.href = `${process.env.NEXT_PUBLIC_API_URL}/auth/login`;
    };

    return (
        <div className="w-full h-full flex select-none text-center">
            <div className="flex-[3] bg-gradient-to-b from-primary to-primary-dark flex flex-col items-center justify-center px-5 text-white shadow-[5px_0px_5px_0px_rgba(0,0,0,0.25)]">
                <div className="animate-bounce [animation-iteration-count:2] [animation-fill-mode:forwards] flex flex-col items-center">
                    <LadyDevilsLogo className="w-full max-w-[20rem] h-auto"/>
                    <span className="text-lg px-8">Built for Duke Women’s Flag Football</span>
                </div>
                
            </div>
            
            <div className="flex-[4] flex items-center justify-center pb-32">
                <div className="w-[424px] flex flex-col gap-4 m-5">
                    <span className="text-3xl font-bold">Welcome to Lady Devils Hub!</span>
                    <span className="text-base text-foreground/60">Everything you need to stay connected with the team.</span>
                    <div className="flex flex-col gap-2 p-1 py-8 mt-1 border-t-1 border-b-1 border-foreground/25 relative">
                        <button 
                            onClick={ handleLogin } 
                            disabled={ dukeButtonSelect }
                            className={` w-full bg-navigation rounded-[5px] font-body font-semibold text-white p-2 hover:bg-primary ${ dukeButtonSelect ? "cursor-wait opacity-50" : "hover:cursor-pointer"}`}>Continue with Duke SSO</button>

                        <AlertIcon className="text-[#BDBCE1] text-[1.5rem] stroke-75 absolute -bottom-3 left-1/2"/>
                    </div>
                    
                    <span className="text-foreground/60 text-sm mt-10">Need help signing in?  Please contact an administrator.</span>
                </div>
                
            </div>
        </div>
  );
}