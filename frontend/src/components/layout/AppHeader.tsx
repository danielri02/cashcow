
import { AppBar, Toolbar, Typography, Box, Button } from '@mui/material'


//function AppHeader({username, role, onLogout}) {
function AppHeader() {
    return <>
        <AppBar position="static">
            <Toolbar>
                <Typography variant="h6" component="h1">
                    CashCow Management Center
                </Typography>
                {/* {username && (
                    <Box sx={{display:"flex",alignItems:"center",gap:2}}>
                        <Typography variant='body2'>{username}({role})</Typography>
                        <Button color="inherit" onClick={onLogout}>Log Out</Button>
                    </Box>
                )} */}
            </Toolbar>
        </AppBar>
    </>
}

export default AppHeader