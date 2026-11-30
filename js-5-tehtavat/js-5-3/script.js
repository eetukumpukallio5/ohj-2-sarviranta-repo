"use strict";

const apiform = document.querySelector("form");
apiform.addEventListener("submit", async function (evt) {
  evt.preventDefault();
  const code = document.querySelector("input[name=q]").value;
  try {
    const response = await fetch(
      `https://api.tvmaze.com/search/shows?q=${code}`,
    );
    const jsonData = await response.json();

    const results = document.querySelector("#results");
    results.innerHTML = "";
    const length = jsonData.length;
    for (let i = 0; i < length; i++) {
      let article = document.createElement("article");
      article.innerHTML = `<h2>${jsonData[i].show.name}</h2><a target="_blank">${jsonData[i].show.url}</a><img src="${jsonData[i].show.image?.medium}" alt="${jsonData[i].show.name}"><div>${jsonData[i].show.summary}</div>`;
      results.appendChild(article);
    }
  } catch (error) {
    console.log(error.message);
  }
});
