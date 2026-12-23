export default function PublicLayout({ children }: { children: React.ReactNode }) {
  return (
    <main className="light h-full w-full bg-white bg-gradient-to-b from-background/50 to-background text-foreground">
      {children}
    </main>
  );
}