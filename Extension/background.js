chrome.tabs.onUpdated.addListener((tabId, changeInfo, tab) => {

    if (changeInfo.status === "complete" && tab.url) {

        const event = {
            event: "TAB_UPDATED",
            url: tab.url,
            title: tab.title,
            timestamp: new Date().toISOString()
        };

        fetch("http://localhost:8000/events", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(event)
        });
    }
});