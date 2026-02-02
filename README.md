# RideFlow

A modern, full-stack ride-sharing application built with **FastAPI** (Backend) and **React/Vite** (Frontend). This project demonstrates a real-time transport platform where users can book rides and captains (drivers) can accept them, featuring live location tracking and interactive maps.

## 🚀 Features

- **User & Captain Roles**: Separate interfaces and authentication for Riders (Users) and Drivers (Captains).
- **Real-time Ride Booking**: Instant ride requests and matching logic.
- **Live Location Tracking**: Real-time integration with Google Maps to show driver and user locations.
- **Socket.IO Integration**: Seamless, bi-directional communication for status updates without page reloads.
- **Interactive Maps**: Route plotting, distance calculation, and visual location markers.
- **Modern UI/UX**: Built with Tailwind CSS and GSAP for smooth animations and a premium feel.

## 🛠️ Tech Stack

### Backend
- **Framework**: [FastAPI](https://fastapi.tiangolo.com/) - High-performance Python web framework.
- **Database**: MongoDB (via `motor` or standard driver) - NoSQL database for flexible data storage.
- **Real-time**: `python-socketio` - For WebSocket connections.
- **Validation**: Pydantic - Data validation and settings management.

### Frontend
- **Framework**: [React](https://react.dev/) with [Vite](https://vitejs.dev/) - Fast development build tool.
- **Styling**: [Tailwind CSS](https://tailwindcss.com/) - Utility-first CSS framework.
- **Animations**: [GSAP](https://gsap.com/) - GreenSock Animation Platform.
- **Maps**: `@react-google-maps/api` - Google Maps integration for React.
- **State/Icons**: React Context API, Remix Icons.

## ⚙️ Environment Setup

Before running the project, you need to set up the environment variables.

1. **Backend**: Create a `.env` file in the `backend/` directory with the following variables:
    ```env
    DB_CONNECT=mongodb+srv://<your_mongo_connection_string>
    PORT=8000
    JWT_SECRET=<your_super_secret_key>
    GOOGLE_MAPS_API=<your_google_maps_api_key>
    ```

2. **Frontend**: Ensure you have valid API keys (like Google Maps) configured in your frontend code or environment files if applicable.

## 🏃 Run the Project
0. Clone the Repo
   ```
   git clone https://github.com/jbittu/RideFlow-App.git
   ```

### Backend

1. Navigate to the backend directory:
   ```bash
   cd backend
   ```
2. Create and activate virtual environment:
   ```bash
   python -m venv .venv
   # Windows
   .venv\Scripts\activate
   # Mac/Linux
   source .venv/bin/activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Start the server:
   ```bash
   python main.py
   ```
   The backend will start at `http://localhost:8000`.

### Frontend
1. Navigate to the frontend directory:
   ```bash
   cd frontend
   ```
2. Install dependencies:
   ```bash
   npm install
   ```
3. Start the development server:
   ```bash
   npm run dev
   ```
   The frontend will start at `http://localhost:5173`.

## 📖 Usage Guide

1. **Registration**:
   - Open the app in your browser.
   - Create a **User** account to book rides.
   - Create a **Captain** account (in a separate browser or incognito window) to accept rides.

2. **Booking a Ride (User)**:
   - Login as a User.
   - Enter your pickup and destination locations.
   - Select a vehicle type (Car, Moto, Auto) and confirm the ride.

3. **Accepting a Ride (Captain)**:
   - Login as a Captain.
   - You will receive a popup notification when a user requests a ride nearby.
   - Click "Accept" into confirm the ride.

4. **Ride Flow**:
   - Once accepted, both parties see the live tracking screen.
   - The Captain proceeds to the pickup location.
   - Otp verification (if implemented) ensures the correct passenger.
   - The ride completes upon reaching the destination.

## 📂 Folder Structure

```
RideFlow-App/
├── backend/
│   ├── app/
│   │   ├── core/       # Config, Database
│   │   ├── models/     # Pydantic Schemas
│   │   ├── routers/    # API Routes
│   │   └── services/   # Business Logic
│   ├── main.py         # App Entry Point
│   └── requirements.txt
├── frontend/
│   ├── src/
│   │   ├── assets/     # Static Assets
│   │   ├── components/ # UI Components
│   │   ├── context/    # Global State
│   │   └── pages/      # Route Pages
│   └── package.json
└── README.md
```

## 🤝 Contributing

Contributions are welcome!
1. Fork the repo.
2. Create a feature branch (`git checkout -b feature/cool-feature`).
3. Commit changes (`git commit -m 'Add cool feature'`).
4. Push to branch (`git push origin feature/cool-feature`).
5. Open a Pull Request.
