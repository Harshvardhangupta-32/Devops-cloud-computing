// const axios=require('axios');
// const cheerio=require('cheerio');
// const URL='https://news.ycombinator.com/';
// axios.get(URL)
// .then(response =>{
//     const html=response.data;
//     const $=cheerio.load(html)
//     const headLines=[]

//     $('a.storylink,a.titlelink').each((index,element)=>{
//         const title=$(element).text();
//         const link=$(element).attr('href');
//         headlines.push({title,link});
//     })
// })
const axios = require('axios');
const cheerio = require('cheerio');

const URL = 'https://news.ycombinator.com/';

axios.get(URL)
.then(response => {
    const html = response.data;
    const $ = cheerio.load(html);
    const headLines = [];

    // Updated selector for current Hacker News structure
    $('span.titleline > a').each((index, element) => {
        const title = $(element).text();
        const link = $(element).attr('href');
        headLines.push({ title, link });
    });
    
    console.log('Headlines found:', headLines.length);
    headLines.forEach((headline, index) => {
        console.log(`${index + 1}. ${headline.title}`);
        console.log(`   Link: ${headline.link}`);
        console.log('');
    });
})
.catch(error => {
    console.error('Error scraping data:', error.message);
});