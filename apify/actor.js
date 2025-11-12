// Apify Actor template for AetherScope (MVP)
// This Actor runs the local Python orchestration script. Customize to deploy on Apify platform.
const { exec } = require('child_process');

console.log('Starting AetherScope Apify actor (template)');

exec('python run_mvp.py', (err, stdout, stderr) => {
    if (err) {
        console.error('Error running run_mvp.py', err);
        process.exit(1);
    }
    console.log(stdout);
    if (stderr) console.error(stderr);
});
