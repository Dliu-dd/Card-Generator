const puppeteer = require("puppeteer");

const SITE = process.env.SITE || 'http://localhost';
const ADMIN_EMAIL = process.env.ADMIN_EMAIL;
const ADMIN_PASSWORD = process.env.ADMIN_PASSWORD;

const sleep = async s => new Promise(resolve => setTimeout(resolve, 1000 * s));

const visit = async url => {
	let browser
	try {
    url = new URL(url);
		browser = await puppeteer.launch({
			headless: true,
			args: ["--disable-gpu", "--no-sandbox"],
			executablePath: "/usr/bin/chromium-browser",
		});
		const context = await browser.createIncognitoBrowserContext();
		const page = await context.newPage();

    console.log(`SITE : ${SITE}`)
    console.log(`url : ${url}`)
		console.log(`ADMIN EMAIL : ${ADMIN_EMAIL}`)
		console.log(`ADMIN PASSWORD : ${ADMIN_PASSWORD}`)
		await page.goto(SITE);
		await sleep(1);
		await page.type("input[name='email']", ADMIN_EMAIL);
		await page.type("input[name='password']", ADMIN_PASSWORD);
		await page.click("#submit");
		await sleep(1);
    await page.goto(url, { timeout: 10000 });
    await sleep(3);
		await browser.close();
	} catch (e) {
		console.log(e);
	} finally {
		if (browser) await browser.close();
	}
}

module.exports = visit
