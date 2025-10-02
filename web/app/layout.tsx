export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="ru">
      <body style={{ margin: 0, fontFamily: "Inter, system-ui, Arial" }}>
        <div style={{ maxWidth: 980, margin: "0 auto", padding: 24 }}>
          <h1>Vet Spaces</h1>
          <p style={{ opacity: 0.7, marginTop: -8 }}>
            Запрос к одному или всем пространствам. MVP
          </p>
          {children}
        </div>
      </body>
    </html>
  );
}
