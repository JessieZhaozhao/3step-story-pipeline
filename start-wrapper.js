const { spawn } = require('child_process');
const fs = require('fs');
const child = spawn('C:\\Users\\xingrongyin\\.workbuddy\\binaries\\node\\versions\\22.12.0\\node.exe', ['C:\\Users\\xingrongyin\\WorkBuddy\\2026-06-10-task-5\\writing-pipeline\\server.js'], { stdio: 'inherit' });
child.on('exit', (code) => { process.exit(code); });
