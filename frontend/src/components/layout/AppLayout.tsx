import { Box } from "@mui/material"
import AppHeader from "./AppHeader"
import Sidebar from "./AppSidebar"
import { Outlet } from "react-router"


function AppLayout() {
    return <>
        <Box sx={{ width: "100%" }}>
            <AppHeader />
            <Box sx={{ display: "flex" }}>
                <Sidebar />
                <Box sx={{ p: 3 }}>
                    <Outlet />
                </Box>
            </Box>
        </Box>
    </>
}

export default AppLayout