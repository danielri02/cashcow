
import { AppBar, Toolbar, Typography, Box, Button } from '@mui/material'
import logo from '../../assets/out.png'


function AppHeader({ username, role, onLogout }: any) {
    return <>
        <AppBar position="static" sx={{ maxHeight: "5%" }}>
            <Toolbar>
                <img src={logo} alt="Logo" style={{ height: "70%", }} />
                <Typography variant="h4" component="h1">
                    CashCow Management Center
                </Typography>
                <Box sx={{ flexGrow: 1 }} />
                {username && (
                    <Box sx={{display:"flex",gap:2}}>
                        <Typography variant='h6'>{username} ({role})</Typography>
                        <Button color="inherit" onClick={onLogout}>Log Out</Button>
                    </Box>
                )}
            </Toolbar>
        </AppBar>
    </>
}

export default AppHeader