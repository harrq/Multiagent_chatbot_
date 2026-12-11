
const form = document.getElementById('research-form');
const topicInput = document.getElementById('topic');
const submit = document.getElementById('submit');
const statusBox = document.getElementById('status');
const statusText = document.getElementById('status-text');
const errorBox = document.getElementById('error');
const results = document.getElementById('results');
const copyButton = document.getElementById('copy');

let reportText = '';

// Convert API response into text
function asText(value) {
    if (typeof value === 'string') {
        return value;
    }

    if (Array.isArray(value)) {
        return value.map(item =>
            typeof item === 'string'
                ? item
                : (item?.text || '')
        ).filter(Boolean).join('\n');
    }

    return value == null
        ? ''
        : JSON.stringify(value, null, 2);
}


// Format bold text
function appendInline(element, text) {

    const parts = text.split(/(\*\*[^*]+\*\*)/g);

    for (const part of parts) {

        if (part.startsWith('**') && part.endsWith('**')) {

            const strong = document.createElement('strong');
            strong.textContent = part.slice(2, -2);
            element.append(strong);

        } else {

            element.append(document.createTextNode(part));
        }
    }
}


// Render research content
function render(id, value) {

    const target = document.getElementById(id);

    target.replaceChildren();

    let list = null;

    for (const line of asText(value).split('\n')) {

        const heading = line.match(/^#{1,6}\s+(.+)$/);
        const bullet = line.match(/^\s*[-*]\s+(.+)$/);

        if (bullet) {

            if (!list) {
                list = document.createElement('ul');
                target.append(list);
            }

            const li = document.createElement('li');

            appendInline(li, bullet[1]);

            list.append(li);

            continue;
        }

        list = null;

        if (!line.trim()) continue;

        const node = document.createElement(
            heading ? 'h4' : 'p'
        );

        appendInline(node, heading ? heading[1] : line);

        target.append(node);
    }

    if (!target.childNodes.length) {
        target.textContent = 'No content returned.';
    }
}


// Handle research form submission
form.addEventListener('submit', async event => {

    event.preventDefault();

    const topic = topicInput.value.trim();

    if (!topic) {
        topicInput.focus();
        return;
    }

    // Show loading indicator
    submit.disabled = true;
    results.hidden = true;
    errorBox.hidden = true;
    statusBox.hidden = false;

    statusText.textContent =
        'Research in progress. The agents are working on your request.';

    copyButton.textContent = 'Copy report';

    try {

        // Send request to FastAPI backend
        const response = await fetch('/api/research', {

            method: 'POST',

            headers: {
                'Content-Type': 'application/json'
            },

            body: JSON.stringify({
                topic: topic
            })
        });

        // Receive backend response
        const data = await response.json();

        if (!response.ok) {

            throw new Error(
                typeof data.detail === 'string'
                    ? data.detail
                    : 'Research request failed.'
            );
        }

        // Display research topic
        document.getElementById('result-topic').textContent =
            data.topic || topic;

        reportText = asText(data.report);

        // Display writer report
        render('report', data.report);

        // Display critic feedback
        render('feedback', data.feedback);

        // Display Tavily search results
        render('search-results', data.search_results);

        // Display BeautifulSoup content
        render('scraped-content', data.scraped_content);

        results.hidden = false;

    } catch (error) {

        errorBox.textContent =
            error.message || 'Unable to connect to the server.';

        errorBox.hidden = false;

    } finally {

        statusBox.hidden = true;
        submit.disabled = false;
    }
});


// Copy research report
copyButton.addEventListener('click', async () => {

    try {

        await navigator.clipboard.writeText(reportText);

        copyButton.textContent = 'Copied!';

    } catch {

        copyButton.textContent = 'Copy failed — select report text';
    }
});
