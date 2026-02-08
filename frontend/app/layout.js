import '../src/styles/globals.css';
import { NotificationProvider } from '../src/contexts/NotificationContext';

export default function RootLayout({ children }) {
  return (
    <html lang="en">
      <body>
        <NotificationProvider>
          {children}
        </NotificationProvider>
      </body>
    </html>
  );
}