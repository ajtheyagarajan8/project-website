import fetch from "node-fetch"

const url = "https://api.data.abs.gov.au/rest/dataflow/ABS";

fetch(url)
  .then(res => res.text())
  .then(xml => {
    console.log(xml.slice(0, 1000)); // preview XML
  })
  .catch(err => console.error(err));
