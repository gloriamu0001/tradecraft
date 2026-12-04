# Whole examples: Build a small single-page tool

Whole pieces of Simon Willison's work. **License note:** the tool code below comes from his repository github.com/simonw/tools, licensed under the Apache License 2.0, and stays under that license, not under this skill's license. The prompts come from his public build conversations and remain his. They are quoted here as examples, with their sources.

Each example gives the prompts as he sent them, then the tool's code as it stood in the public repository on 4 December 2026, which may hold later changes than the first build. The development history is copied from the colophon page (https://tools.simonwillison.net/colophon); lines that start "> " there are prompts he typed. The model's replies in the transcripts are left out, because they are not his work. Code: https://github.com/simonw/tools.

## escape-entities, 2024

His messages in the build conversation (https://gist.github.com/simonw/77f91b65e29f43083f9510ae0c19a128), word for word:

````text
--- Message 1 ---
Build an artifact (no react) where I can paste text into a textarea and it will return that text with all HTML entities - single and double quotes and less than greater than ampersand - correctly escaped. The output should be in a textarea accompanied by a "Copy to clipboard" button which changes text to "Copied!" for 1.5s after you click it. Make it mobile friendly

--- Message 2 ---
Add detailed documentation directly under the heading saying what the tool does, and make the labels bold and display block and give them a bit of margin before the textareas

--- Message 3 ---
Move that documentation to the very bottom of the page

````

Development history from the colophon page:

````text
Development history (2 commits)
4ac8c4
October 19, 2024 15:43
Create escape-entities.html
https://gist.github.com/simonw/77f91b65e29f43083f9510ae0c19a128
d8fd1ad
November 04, 2025 20:33
Add radio button to escape-entities tool ( #103 )
* Add radio button to toggle between escape and unescape modes
- Added radio buttons to switch between Escape and Unescape modes
- Implemented unescapeHTML function to convert HTML entities back to characters
- Updated output label to dynamically reflect the current mode
- Enhanced documentation to explain both modes of operation
- Added CSS styling for the mode selector controls
* Add support for numeric HTML entities in unescape mode
- Added decoding of decimal numeric entities (e.g., & #34 ;)
- Added decoding of hexadecimal numeric entities (e.g., &#x22;)
- Updated documentation to reflect numeric entity support
- Now handles all numeric character references, not just named entities
* Improve Unescape mode documentation for clarity
- Reorganized documentation into clearer format
- Grouped entity types with better visual separation
- Used arrow notation (→) for better readability
- Consolidated examples to reduce clutter
- Added clearer description of use cases
---------
Co-authored-by: Claude <noreply@anthropic.com>
````

The tool, `escape-entities.html`:

````html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>HTML Entity Escaper</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            max-width: 600px;
            margin: 0 auto;
            padding: 20px;
            box-sizing: border-box;
        }
        textarea {
            width: 100%;
            height: 150px;
            margin-bottom: 10px;
            padding: 5px;
            box-sizing: border-box;
        }
        button {
            background-color: #4CAF50;
            border: none;
            color: white;
            padding: 10px 20px;
            text-align: center;
            text-decoration: none;
            display: inline-block;
            font-size: 16px;
            margin: 4px 2px;
            cursor: pointer;
            border-radius: 4px;
        }
        label {
            font-weight: bold;
            display: block;
            margin-top: 15px;
            margin-bottom: 5px;
        }
        .mode-selector {
            margin: 15px 0;
            padding: 10px;
            background-color: #f8f8f8;
            border-radius: 4px;
        }
        .mode-selector label {
            display: inline;
            font-weight: normal;
            margin-left: 5px;
            margin-right: 15px;
        }
        .mode-selector input[type="radio"] {
            cursor: pointer;
        }
        .documentation {
            background-color: #f0f0f0;
            padding: 15px;
            border-radius: 4px;
            margin-top: 30px;
        }
    </style>
</head>
<body>
    <h1>HTML Entity Escaper</h1>

    <div class="mode-selector">
        <strong>Mode:</strong>
        <input type="radio" id="escapeMode" name="mode" value="escape" checked>
        <label for="escapeMode">Escape</label>
        <input type="radio" id="unescapeMode" name="mode" value="unescape">
        <label for="unescapeMode">Unescape</label>
    </div>

    <label for="input">Input:</label>
    <textarea id="input" placeholder="Paste your text here"></textarea>
    <label for="output" id="outputLabel">Output (with escaped entities):</label>
    <textarea id="output" readonly></textarea>
    <button id="copyButton">Copy to clipboard</button>

    <div class="documentation">
        <h2>What this tool does:</h2>
        <p>This HTML Entity tool helps you convert between special characters and their corresponding HTML entities. It works in two modes:</p>

        <h3>Escape Mode (default):</h3>
        <p>Converts special characters to HTML entities. This is useful when you need to display code or text containing HTML syntax on a web page without it being interpreted as actual HTML.</p>
        <ul>
            <li><code>&</code> becomes <code>&amp;amp;</code></li>
            <li><code><</code> becomes <code>&amp;lt;</code></li>
            <li><code>></code> becomes <code>&amp;gt;</code></li>
            <li><code>"</code> becomes <code>&amp;quot;</code></li>
            <li><code>'</code> becomes <code>&amp;#39;</code></li>
        </ul>

        <h3>Unescape Mode:</h3>
        <p>Converts HTML entities back to their original characters. This is useful when you have HTML-encoded text and need to decode it for readability or further processing.</p>

        <p><strong>Supported formats:</strong></p>
        <ul>
            <li><strong>Named entities:</strong> <code>&amp;amp;</code> → <code>&</code>, <code>&amp;lt;</code> → <code><</code>, <code>&amp;gt;</code> → <code>></code>, <code>&amp;quot;</code> → <code>"</code></li>
            <li><strong>Decimal numeric entities:</strong> <code>&amp;#34;</code> → <code>"</code>, <code>&amp;#160;</code> → non-breaking space</li>
            <li><strong>Hexadecimal numeric entities:</strong> <code>&amp;#x22;</code> → <code>"</code>, <code>&amp;#xA0;</code> → non-breaking space</li>
        </ul>

        <p>The tool handles all standard HTML entities and any numeric character reference.</p>

        <p>To use the tool, select your desired mode (Escape or Unescape), then paste your text into the input box. The converted text will automatically appear in the output box. You can then copy the result to your clipboard using the "Copy to clipboard" button.</p>
    </div>

    <script>
        const input = document.getElementById('input');
        const output = document.getElementById('output');
        const outputLabel = document.getElementById('outputLabel');
        const copyButton = document.getElementById('copyButton');
        const escapeModeRadio = document.getElementById('escapeMode');
        const unescapeModeRadio = document.getElementById('unescapeMode');

        function escapeHTML(text) {
            const entities = {
                '&': '&amp;',
                '<': '&lt;',
                '>': '&gt;',
                '"': '&quot;',
                "'": '&#39;'
            };
            return text.replace(/[&<>"']/g, char => entities[char]);
        }

        function unescapeHTML(text) {
            const entities = {
                '&amp;': '&',
                '&lt;': '<',
                '&gt;': '>',
                '&quot;': '"',
                '&#39;': "'",
                '&#x27;': "'"
            };
            // First handle named entities and hex/decimal entities we know about
            let result = text.replace(/&amp;|&lt;|&gt;|&quot;|&#39;|&#x27;/g, entity => entities[entity]);
            // Then handle any decimal numeric entities like &#34;
            result = result.replace(/&#(\d+);/g, (match, dec) => String.fromCharCode(dec));
            // Then handle any hexadecimal numeric entities like &#x22;
            result = result.replace(/&#x([0-9a-fA-F]+);/g, (match, hex) => String.fromCharCode(parseInt(hex, 16)));
            return result;
        }

        function processText() {
            const mode = document.querySelector('input[name="mode"]:checked').value;
            if (mode === 'escape') {
                output.value = escapeHTML(input.value);
                outputLabel.textContent = 'Output (with escaped entities):';
            } else {
                output.value = unescapeHTML(input.value);
                outputLabel.textContent = 'Output (with unescaped entities):';
            }
        }

        input.addEventListener('input', processText);
        escapeModeRadio.addEventListener('change', processText);
        unescapeModeRadio.addEventListener('change', processText);

        copyButton.addEventListener('click', () => {
            output.select();
            document.execCommand('copy');
            copyButton.textContent = 'Copied!';
            setTimeout(() => {
                copyButton.textContent = 'Copy to clipboard';
            }, 1500);
        });
    </script>
</body>
</html>
````

## sql-pretty-printer, 2025

His messages in the build conversation (https://gist.github.com/simonw/2b1e9976fea563169433655bf559a428), word for word:

````text
--- Message 1 ---
Build a SQLite pretty-printer tool - I can paste SQL into a textarea and a textarea below updates with that SQL pretty-printed

Include a "Copy to clipboard" button with text that switches to "Copied" after it is clicked and switches back 1.5s later - but the button is only visible if the second textarea is populated

--- Message 2 ---
what are some options for npm libraries that might help here?

--- Message 3 ---
does it have any other formatting options? Add those - also default it to SQLite and have the copy to clipboard button show below the formatted sql textarea

--- Message 4 ---
Ditch the uppercase checkbox, and set the default keyword case to preserve

--- Message 5 ---
```
Uncaught Error: TypeError: control is null
```

--- Message 6 ---
get rid of lines between queries

--- Message 7 ---
Error formatting SQL: linesBetweenQueriesInput is null

--- Message 8 ---
drop Identifier case

````

Development history from the colophon page:

````text
Development history (1 commit)
71a762d
February 03, 2025 22:38
sql-pretty-printer.html
https://gist.github.com/simonw/2b1e9976fea563169433655bf559a428
````

The tool, `sql-pretty-printer.html`:

````html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>SQL Pretty Printer</title>
  <style>
  * {
    box-sizing: border-box;
  }

  body {
    font-family: Helvetica, Arial, sans-serif;
    max-width: 800px;
    margin: 0 auto;
    padding: 20px;
  }

  h1 {
    color: #333;
    margin-bottom: 24px;
  }

  .container {
    display: flex;
    flex-direction: column;
    gap: 20px;
  }

  .field {
    display: flex;
    flex-direction: column;
    gap: 8px;
  }

  label {
    font-weight: bold;
    color: #555;
  }

  textarea {
    width: 100%;
    min-height: 200px;
    padding: 12px;
    border: 1px solid #ccc;
    border-radius: 4px;
    font-size: 16px;
    font-family: monospace;
    resize: vertical;
  }

  textarea:focus {
    outline: none;
    border-color: #666;
  }

  .controls {
    display: flex;
    flex-wrap: wrap;
    gap: 16px;
    margin-bottom: 20px;
  }

  .control-group {
    display: flex;
    align-items: center;
    gap: 8px;
  }

  select {
    padding: 8px;
    border: 1px solid #ccc;
    border-radius: 4px;
    font-size: 16px;
  }

  .copy-button {
    display: none;
    margin-top: 8px;
    padding: 8px 16px;
    background: #007bff;
    color: white;
    border: none;
    border-radius: 4px;
    cursor: pointer;
    font-size: 14px;
  }

  .copy-button:hover {
    background: #0056b3;
  }

  input[type="number"] {
    width: 60px;
    padding: 8px;
    border: 1px solid #ccc;
    border-radius: 4px;
    font-size: 16px;
  }

  input[type="checkbox"] {
    width: 16px;
    height: 16px;
  }
  </style>
</head>
<body>
  <h1>SQL Pretty Printer</h1>
  
  <div class="container">
    <div class="controls">
      <div class="control-group">
        <label for="dialect">Dialect:</label>
        <select id="dialect">
          <option value="sqlite">SQLite</option>
          <option value="sql">Standard SQL</option>
          <option value="postgresql">PostgreSQL</option>
          <option value="mysql">MySQL</option>
        </select>
      </div>

      <div class="control-group">
        <label for="tabWidth">Tab width:</label>
        <input type="number" id="tabWidth" value="2" min="1" max="8">
      </div>

      <div class="control-group">
        <label for="keywordCase">Keyword case:</label>
        <select id="keywordCase">
          <option value="preserve">preserve</option>
          <option value="upper">UPPER</option>
          <option value="lower">lower</option>
        </select>
      </div>

      <div class="control-group">
        <label for="indentStyle">Indent style:</label>
        <select id="indentStyle">
          <option value="standard">Standard</option>
          <option value="tabularLeft">Tabular (left)</option>
          <option value="tabularRight">Tabular (right)</option>
        </select>
      </div>
    </div>

    <div class="field">
      <label for="input">Input SQL:</label>
      <textarea id="input" spellcheck="false"></textarea>
    </div>

    <div class="field">
      <label for="output">Formatted SQL:</label>
      <textarea id="output" readonly spellcheck="false"></textarea>
    </div>
    
    <button class="copy-button">Copy to clipboard</button>
  </div>

  <script src="https://cdnjs.cloudflare.com/ajax/libs/sql-formatter/12.2.3/sql-formatter.min.js"></script>
  <script type="module">
const inputArea = document.getElementById('input')
const outputArea = document.getElementById('output')
const copyButton = document.querySelector('.copy-button')
const dialectSelect = document.getElementById('dialect')
const tabWidthInput = document.getElementById('tabWidth')
const uppercaseCheckbox = document.getElementById('uppercase')
const keywordCaseSelect = document.getElementById('keywordCase')
const indentStyleSelect = document.getElementById('indentStyle')

function formatSQL(sql) {
  if (!sql.trim()) return ''
  
  try {
    const options = {
      language: dialectSelect.value,
      tabWidth: parseInt(tabWidthInput.value, 10),
      keywordCase: keywordCaseSelect.value,
      indentStyle: indentStyleSelect.value
    }
    
    return sqlFormatter.format(sql, options)
  } catch (err) {
    return `Error formatting SQL: ${err.message}`
  }
}

function updateFormatting() {
  const formatted = formatSQL(inputArea.value)
  outputArea.value = formatted
  copyButton.style.display = formatted ? 'block' : 'none'
}

// Add event listeners to all controls
const controls = [
  inputArea, dialectSelect, tabWidthInput, 
  keywordCaseSelect, indentStyleSelect
]

controls.forEach(control => {
  control.addEventListener('input', updateFormatting)
  control.addEventListener('change', updateFormatting)
})

copyButton.addEventListener('click', async () => {
  try {
    await navigator.clipboard.writeText(outputArea.value)
    copyButton.textContent = 'Copied!'
    setTimeout(() => {
      copyButton.textContent = 'Copy to clipboard'
    }, 1500)
  } catch (err) {
    console.error('Failed to copy:', err)
  }
})
</script>
</body>
</html>
````

## jina-reader, 2024, with its 2025 model step and run-time prompt

His prompts to the coding agent for the model step (https://gist.github.com/simonw/f768916929eb5b7268354ddcb1021b94), word for word:

````text
Run against https://github.com/simonw/tools

inspired by the code in haiku.html add a feature to jina-reader.html where after the markdown has been fetched a new UI thing appears 
  below it with a textarea for a system prompt and a button to "Run prompt" - when clicked that button should send the system prompt and 
  the retrieved HTML to Claude 3.5 Haiku and display the resulting text as rendered markdown below on the page, plus a copy-to-clipboard 
  button that copies that markdown. The default system prompt should be: You summarize the pasted in text. Start with a overall summary in
   a single paragraph. Then show a bullet pointed list of the most interesting illustrative quotes from the piece. Then a bullet point 
  list of the most unusual ideas. Finally provide a longer summary that covers points not included already

modify jina-reader.html to hide the whole #prompt-section area until after the first step has run and markdown has been retrieved. Also 
  use the model with ID claude-3-5-haiku-latest and send the system prompt using the "system": "prompt goes here" top level JSON property - then send the previously retrieved markdown as a user message. Style the copy to clipboard button like the other buttons. Change the 
  heading from "Generate summary with Claude" to "Run a prompt with Claude"

add line-height 1.2 to the prompt-result bit and generally make the typography a bit nicer
````

Development history from the colophon page:

````text
Development history (6 commits)
7acfb0
October 14, 2024 09:24
Create jina-reader.html
https://gist.github.com/simonw/053b271e023ed1b834529e2fbd0efc3b
5a8732
October 14, 2024 10:51
Improvements to Jina Reader tool
https://gist.github.com/simonw/e56d55e6a87a547faac7070eb912b32d
206d99
October 14, 2024 18:01
box-sizing: border-box on iframe
727bbf
October 14, 2024 18:14
Alternative output options
https://gist.github.com/simonw/e0a841a580038d15c7bf22bd7d104ce3
7d7e2c
February 12, 2025 08:45
Optionally run Jina reader output through Claude with summary prompt
https://gist.github.com/simonw/f768916929eb5b7268354ddcb1021b94
0e83c1a
December 04, 2025 18:07
Improve mobile design for jina-reader ( #140 )
- Stack form elements vertically on mobile with full-width inputs
- Use flexbox layout with 12px gap between elements
- Increase touch target size with larger padding (10px 12px)
- Add subtle border-radius (6px) to inputs, buttons, and iframe
- Add focus states with green accent color
- Switch to row layout on screens >= 540px
- Add subtle active state animation on buttons
Co-authored-by: Claude <noreply@anthropic.com>
````

The tool, `jina-reader.html`:

````html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Jina Reader</title>
    <script src="https://cdnjs.cloudflare.com/ajax/libs/marked/4.0.2/marked.min.js"></script>
    <style>
        body {
            font-family: Helvetica, sans-serif;
            max-width: 800px;
            margin: 0 auto;
            padding: 20px;
            box-sizing: border-box;
        }
        h1 {
            font-size: 24px;
            margin-bottom: 16px;
        }
        h1 + p {
            margin-bottom: 20px;
            color: #666;
        }
        #url-form {
            display: flex;
            flex-direction: column;
            gap: 12px;
        }
        #url-input, #format-select, #submit-btn, #markdown-raw, .copy-btn, #prompt-textarea, #run-prompt-btn {
            font-size: 16px;
            padding: 10px 12px;
            box-sizing: border-box;
            border-radius: 6px;
        }
        #url-input, #format-select {
            width: 100%;
            border: 1px solid #ccc;
            background: #fff;
        }
        #url-input:focus, #format-select:focus, #prompt-textarea:focus {
            outline: none;
            border-color: #4CAF50;
            box-shadow: 0 0 0 2px rgba(76, 175, 80, 0.2);
        }
        #submit-btn, .copy-btn, #run-prompt-btn {
            background-color: #4CAF50;
            color: white;
            border: none;
            cursor: pointer;
            font-weight: 500;
        }
        #submit-btn:hover, .copy-btn:hover, #run-prompt-btn:hover {
            background-color: #45a049;
        }
        #submit-btn:active, .copy-btn:active, #run-prompt-btn:active {
            transform: scale(0.98);
        }
        #markdown-raw, #prompt-textarea {
            width: 100%;
            height: 200px;
            margin-top: 20px;
            resize: vertical;
            border: 1px solid #ccc;
        }
        #prompt-textarea {
            height: 100px;
            margin-top: 0;
        }
        #markdown-rendered {
            margin-top: 20px;
            border: 1px solid #ccc;
            padding: 10px;
            overflow-wrap: break-word;
            border-radius: 6px;
        }
        #loading, #prompt-loading {
            display: none;
            margin-top: 20px;
            color: #666;
        }
        #result, #prompt-result {
            display: none;
            line-height: 1.5;
            font-size: 16px;
        }
        #prompt-rendered {
            font-family: system-ui, -apple-system, sans-serif;
            max-width: 65ch;
            margin: 1.5em 0;
        }
        #prompt-rendered p {
            margin: 1em 0;
            line-height: 1.6;
        }
        #prompt-rendered ul {
            margin: 1em 0;
            padding-left: 2em;
        }
        #prompt-rendered li {
            margin: 0.5em 0;
            line-height: 1.4;
        }
        iframe {
            width: 100%;
            height: 500px;
            box-sizing: border-box;
            border: 1px solid #ccc;
            border-radius: 6px;
        }
        @media (min-width: 540px) {
            #url-form {
                flex-direction: row;
                flex-wrap: wrap;
                align-items: center;
            }
            #url-input {
                flex: 1;
                min-width: 200px;
            }
            #format-select {
                width: auto;
                min-width: 140px;
            }
            #submit-btn {
                width: auto;
            }
        }
    </style>
</head>
<body>
    <h1>Jina Reader</h1>
    <p>An interface for the <a href="https://jina.ai/reader/">Jina Reader API</a>.</p>
    <form id="url-form">
        <input type="text" id="url-input" placeholder="Enter URL" required>
        <select id="format-select">
            <option value="markdown">Markdown</option>
            <option value="html">HTML</option>
            <option value="text">Text</option>
            <option value="llm_markdown">LLM Markdown</option>
        </select>
        <button type="submit" id="submit-btn">Submit</button>
    </form>
    <div id="loading">Loading...</div>
    <div id="result">
        <textarea id="markdown-raw" readonly></textarea>
        <button id="copy-btn" class="copy-btn">Copy to clipboard</button>
        <iframe id="markdown-rendered" sandbox></iframe>
    </div>

    <div id="prompt-section" style="margin-top: 2em; padding-top: 2em; border-top: 1px solid #eee; display: none;">
        <h2>Run a prompt with Claude</h2>
        <textarea id="prompt-textarea">Respond in markdown. You summarize the pasted in text. Start with a overall summary in a single paragraph. Then show a bullet pointed list of the most interesting illustrative quotes from the piece. Then a bullet point list of the most unusual ideas. Finally provide a longer summary that covers points not included already</textarea>
        <button id="run-prompt-btn">Run prompt</button>
        <div id="prompt-loading" style="margin: 1em 0; font-style: italic;">Generating...</div>
        <div id="prompt-result">
            <div id="prompt-rendered"></div>
            <button id="prompt-copy-btn" class="copy-btn" style="margin-top: 1em;">Copy to clipboard</button>
        </div>
    </div>

    <script>
        const urlForm = document.getElementById('url-form');
        const urlInput = document.getElementById('url-input');
        const formatSelect = document.getElementById('format-select');
        const loading = document.getElementById('loading');
        const result = document.getElementById('result');
        const markdownRaw = document.getElementById('markdown-raw');
        const copyBtn = document.getElementById('copy-btn');
        const markdownRendered = document.getElementById('markdown-rendered');

        // Claude elements
        const promptTextarea = document.getElementById('prompt-textarea');
        const runPromptBtn = document.getElementById('run-prompt-btn');
        const promptLoading = document.getElementById('prompt-loading');
        const promptResult = document.getElementById('prompt-result');
        const promptRendered = document.getElementById('prompt-rendered');
        const promptCopyBtn = document.getElementById('prompt-copy-btn');

        urlForm.addEventListener('submit', async (e) => {
            e.preventDefault();
            const url = urlInput.value;
            const format = formatSelect.value;
            if (!url) return;

            loading.style.display = 'block';
            result.style.display = 'none';

            try {
                let fetchOptions = {
                    method: 'GET'
                };

                if (format !== 'llm_markdown') {
                    fetchOptions.headers = {
                        "X-Return-Format": format
                    };
                }

                const response = await fetch(`https://r.jina.ai/${url}`, fetchOptions);
                const content = await response.text();
                markdownRaw.value = content;

                let htmlContent;
                if (format === 'html') {
                    htmlContent = content;
                } else {
                    htmlContent = `
                        <html>
                            <head>
                                <style>
                                    body { font-family: Helvetica, sans-serif; line-height: 1.6; color: #333; }
                                    img { max-width: 100%; height: auto; }
                                </style>
                            </head>
                            <body>
                                ${format === 'text' ? `<pre>${content}</pre>` : marked.parse(content)}
                            </body>
                        </html>
                    `;
                }
                markdownRendered.srcdoc = htmlContent;
                result.style.display = 'block';
                document.getElementById('prompt-section').style.display = 'block';
            } catch (error) {
                console.error('Error fetching content:', error);
                markdownRaw.value = 'Error fetching content. Please try again.';
                markdownRendered.srcdoc = '<p>Error fetching content. Please try again.</p>';
                result.style.display = 'block';
                document.getElementById('prompt-section').style.display = 'none';
            } finally {
                loading.style.display = 'none';
            }
        });

        copyBtn.addEventListener('click', () => {
            markdownRaw.select();
            document.execCommand('copy');
            
            const originalText = copyBtn.textContent;
            copyBtn.textContent = 'Copied';
            
            setTimeout(() => {
                copyBtn.textContent = originalText;
            }, 1500);
        });

        // Get the API key from localStorage or prompt the user to enter it
        function getApiKey() {
            let apiKey = localStorage.getItem("ANTHROPIC_API_KEY");
            if (!apiKey) {
                apiKey = prompt("Please enter your Anthropic API key:");
                if (apiKey) {
                    localStorage.setItem("ANTHROPIC_API_KEY", apiKey);
                }
            }
            return apiKey;
        }

        // Handle Claude prompt
        runPromptBtn.addEventListener('click', async () => {
            const apiKey = getApiKey();
            if (!apiKey) {
                alert("API key not found. Please enter your Anthropic API key.");
                return;
            }

            // Get the prompt and content
            const systemPrompt = promptTextarea.value;
            const content = markdownRaw.value;

            if (!content) {
                alert("No content to analyze. Please fetch a URL first.");
                return;
            }

            promptLoading.style.display = 'block';
            promptResult.style.display = 'none';

            try {
                const response = await fetch("https://api.anthropic.com/v1/messages", {
                    method: "POST",
                    headers: {
                        "x-api-key": apiKey,
                        "anthropic-version": "2023-06-01",
                        "content-type": "application/json",
                        "anthropic-dangerous-direct-browser-access": "true"
                    },
                    body: JSON.stringify({
                        model: "claude-3-5-haiku-latest",
                        max_tokens: 4096,
                        system: systemPrompt,
                        messages: [
                            {
                                role: "user",
                                content: content
                            }
                        ]
                    })
                });

                const data = await response.json();
                console.log(JSON.stringify(data, null, 2));
                const markdown = data.content[0].text;
                
                promptRendered.innerHTML = marked.parse(markdown);
                promptResult.style.display = 'block';

                let responseMarkdown = markdown;
                promptRendered.innerHTML = marked.parse(responseMarkdown);

                promptCopyBtn.onclick = () => {
                    navigator.clipboard.writeText(responseMarkdown);
                    const originalText = promptCopyBtn.textContent;
                    promptCopyBtn.textContent = 'Copied';
                    setTimeout(() => {
                        promptCopyBtn.textContent = originalText;
                    }, 1500);
                };

            } catch (error) {
                console.error("Error calling Claude API:", error);
                promptRendered.innerHTML = '<p class="error">Error generating summary. Please try again.</p>';
            } finally {
                promptLoading.style.display = 'none';
            }
        });
    </script>
</body>
</html>
````

## omit-needless-words, 2025, with a run-time prompt

The build chat and the coding-agent session are linked in the history below; the run-time prompt is the constant DEFAULT_PROMPT in the code.

Development history from the colophon page:

````text
Development history (5 commits)
cd0671
November 29, 2025 14:34
Create omit-needless-words.html
Started in Claude Artifacts: https://claude.ai/share/6f5ea171-ebf9-4331-b375-ff2f51f4b5be
Finished it in Claude Code: https://gistpreview.github.io/?7cef84e58eee12bc4600f6d07a6b2388
44d8b0
November 30, 2025 10:50
Upgrade omit-needless-words to use claude-opus-4-5 ( #129 )
Switch from claude-haiku-4-5-20251001 to claude-opus-4-5-20251101 for
improved text analysis quality.
Co-authored-by: Claude <noreply@anthropic.com>
47b070
November 30, 2025 12:35
Add model selection and customizable system prompt to omit-needless-words ( #130 )
* Add model selection and customizable system prompt to omit-needless-words
- Add model selector dropdown defaulting to Haiku 4.5, with options for
Sonnet 4.5 and Opus 4.5
- Add collapsible system prompt editor in a details/summary element
- Save custom prompts to localStorage with buttons to save and reset
- Show visible banner when using a custom prompt with toggle button
to switch back to default
* Increase system prompt textarea font to 14px to avoid mobile zoom
* Increase select and prompt textarea font to 16px to prevent iOS zoom
* Allow toggling back to saved custom prompt from default
* Fix mobile zoom issues and improve custom prompt toggle functionality
- Add viewport meta tag with maximum-scale=1.0 and user-scalable=no
- Remove webkit appearance from select and textarea to prevent zoom triggers
- Improve toggle banner logic for better state management
- Ensure proper toggling between custom and default prompts
🤖 Generated with Claude Code
Co-authored-by: Simon Willison <undefined@users.noreply.github.com>
* Improve custom prompt UI: dynamic button text and clear on default save
- Change save button text to "Update custom prompt" when one exists
- Saving the default prompt (unedited) clears the stored custom prompt
---------
Co-authored-by: Claude <noreply@anthropic.com>
Co-authored-by: claude[bot] <209825114+claude[bot]@users.noreply.github.com>
Co-authored-by: Simon Willison <undefined@users.noreply.github.com>
cad13c
January 07, 2026 16:08
Fix bugs in omit-needless-words ( #203 )
* Fix bugs in omit-needless-words
- Fix variable shadowing: rename inner `text` to `deltaText` to avoid
shadowing the function parameter
- Fix word count statistics: count actual words inside <del> tags
instead of just counting the number of <del> elements (a single tag
like <del>in order</del> contains 2 words, not 1)
* Fix text substitution bug when input contains $ patterns
The String.prototype.replace() method interprets special patterns in
the replacement string ($&, $', $`, $$, $n). If the user's input
contained any of these patterns, the text would not be correctly
substituted into the prompt.
Fix by using a function as the replacement argument, which returns
the text literally without pattern interpretation.
---------
Co-authored-by: Claude <noreply@anthropic.com>
5b63ef8
April 18, 2026 08:47
Add claude-opus-4-7; multi-model token counter ( #269 )
- Add claude-opus-4-7 to model lists in llm-lib.html and omit-needless-words.html
- Rewrite claude-token-counter.html to compare token counts across multiple
models via checkboxes (opus-4-7, opus-4-6, opus-4-5, sonnet-4-6, haiku-4-5).
Defaults to opus-4-7 checked. Results shown as a table with an Nx multiplier
indicator relative to the lowest token count.
https://claude.ai/code/session_01XKgSSPmvN3d5wDwFvgKgsn
Co-authored-by: Claude <noreply@anthropic.com>
````

The tool, `omit-needless-words.html`:

````html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">
  <title>Omit needless words</title>
  <style>
* {
  box-sizing: border-box;
}

body {
  font-family: Helvetica, Arial, sans-serif;
  max-width: 800px;
  margin: 0 auto;
  padding: 40px 20px;
  background: #f5f5f5;
  min-height: 100vh;
}

h1 {
  font-size: 28px;
  font-weight: 600;
  color: #333;
  margin-bottom: 8px;
}

.subtitle {
  color: #666;
  margin-bottom: 32px;
  font-size: 16px;
}

.input-section {
  margin-bottom: 24px;
}

label {
  display: block;
  font-weight: 500;
  margin-bottom: 8px;
  color: #333;
}

textarea {
  width: 100%;
  height: 180px;
  padding: 16px;
  font-size: 16px;
  font-family: Helvetica, Arial, sans-serif;
  border: 2px solid #ddd;
  border-radius: 8px;
  resize: vertical;
  transition: border-color 0.2s;
}

textarea:focus {
  outline: none;
  border-color: #007aff;
}

button {
  background: #007aff;
  color: white;
  border: none;
  padding: 14px 28px;
  font-size: 16px;
  font-weight: 500;
  border-radius: 8px;
  cursor: pointer;
  transition: background 0.2s;
}

button:hover {
  background: #0056b3;
}

button:disabled {
  background: #ccc;
  cursor: not-allowed;
}

.result-section {
  margin-top: 32px;
  display: none;
}

.result-section.visible {
  display: block;
}

.result-box {
  background: white;
  padding: 24px;
  border-radius: 8px;
  border: 2px solid #ddd;
  line-height: 1.8;
  font-size: 18px;
  white-space: pre-wrap;
}

.result-box del {
  background: #ffebee;
  color: #c62828;
  text-decoration: line-through;
  padding: 2px 4px;
  border-radius: 3px;
}

.stats {
  margin-top: 16px;
  padding: 16px;
  background: #e8f5e9;
  border-radius: 8px;
  color: #2e7d32;
  font-size: 14px;
}

.stats.hidden {
  display: none;
}

.streaming-indicator {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  color: #666;
  font-size: 14px;
  margin-bottom: 12px;
}

.streaming-indicator.hidden {
  display: none;
}

.pulse {
  width: 8px;
  height: 8px;
  background: #007aff;
  border-radius: 50%;
  animation: pulse 1s ease-in-out infinite;
}

@keyframes pulse {
  0%, 100% { opacity: 1; }
  50% { opacity: 0.3; }
}

.error {
  background: #ffebee;
  color: #c62828;
  padding: 16px;
  border-radius: 8px;
  margin-top: 16px;
}

.debug-panel {
  margin-top: 32px;
  background: #1e1e1e;
  border-radius: 8px;
  color: #d4d4d4;
  font-family: 'Monaco', 'Menlo', 'Ubuntu Mono', monospace;
  font-size: 12px;
}

.debug-panel summary {
  padding: 12px 16px;
  cursor: pointer;
  background: #2d2d2d;
  border-radius: 8px;
  color: #888;
  user-select: none;
}

.debug-panel[open] summary {
  border-radius: 8px 8px 0 0;
}

.debug-controls {
  display: flex;
  gap: 16px;
  align-items: center;
  padding: 8px 16px;
  background: #252525;
  border-bottom: 1px solid #333;
}

.debug-btn {
  background: #444;
  color: #ddd;
  border: none;
  padding: 6px 12px;
  font-size: 11px;
  border-radius: 4px;
  cursor: pointer;
}

.debug-btn:hover {
  background: #555;
}

.debug-controls label {
  color: #888;
  font-size: 11px;
  display: flex;
  align-items: center;
  gap: 6px;
}

.debug-log {
  max-height: 300px;
  overflow-y: auto;
  padding: 12px 16px;
  border-bottom: 1px solid #333;
}

.debug-log .log-entry {
  padding: 2px 0;
  border-bottom: 1px solid #2a2a2a;
}

.debug-log .log-entry:last-child {
  border-bottom: none;
}

.debug-log .timestamp {
  color: #666;
  margin-right: 8px;
}

.debug-log .log-info {
  color: #6a9fb5;
}

.debug-log .log-success {
  color: #7c9a5e;
}

.debug-log .log-warning {
  color: #d4a656;
}

.debug-log .log-error {
  color: #c75050;
}

.debug-log .log-data {
  color: #9b59b6;
}

.debug-section {
  padding: 12px 16px;
  border-bottom: 1px solid #333;
}

.debug-section:last-child {
  border-bottom: none;
}

.debug-section strong {
  color: #888;
  display: block;
  margin-bottom: 8px;
}

.debug-raw {
  background: #252525;
  padding: 12px;
  border-radius: 4px;
  overflow-x: auto;
  white-space: pre-wrap;
  word-break: break-all;
  max-height: 200px;
  overflow-y: auto;
  margin: 0;
}

#debug-stats {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
  gap: 8px;
}

.stat-item {
  background: #252525;
  padding: 8px 12px;
  border-radius: 4px;
}

.stat-item .stat-label {
  color: #666;
  font-size: 10px;
  text-transform: uppercase;
}

.stat-item .stat-value {
  color: #6a9fb5;
  font-size: 14px;
  font-weight: bold;
}

.options-row {
  display: flex;
  gap: 16px;
  margin-bottom: 16px;
  flex-wrap: wrap;
}

.option-group {
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.option-group label {
  font-weight: 500;
  color: #333;
  font-size: 14px;
}

select {
  padding: 10px 14px;
  font-size: 16px;
  border: 2px solid #ddd;
  border-radius: 8px;
  background: white;
  cursor: pointer;
  transition: border-color 0.2s;
  -webkit-appearance: none;
  -moz-appearance: none;
  appearance: none;
}

select:focus {
  outline: none;
  border-color: #007aff;
}

.prompt-editor {
  margin-bottom: 24px;
  background: #fff;
  border: 2px solid #ddd;
  border-radius: 8px;
}

.prompt-editor summary {
  padding: 12px 16px;
  cursor: pointer;
  font-weight: 500;
  color: #333;
  user-select: none;
}

.prompt-editor summary:hover {
  background: #f9f9f9;
}

.prompt-editor[open] summary {
  border-bottom: 1px solid #ddd;
}

.prompt-editor-content {
  padding: 16px;
}

.prompt-textarea {
  width: 100%;
  height: 300px;
  padding: 12px;
  font-size: 16px;
  font-family: 'Monaco', 'Menlo', 'Ubuntu Mono', monospace;
  border: 1px solid #ddd;
  border-radius: 6px;
  resize: vertical;
  line-height: 1.5;
  -webkit-appearance: none;
  -moz-appearance: none;
  appearance: none;
}

.prompt-textarea:focus {
  outline: none;
  border-color: #007aff;
}

.prompt-buttons {
  display: flex;
  gap: 8px;
  margin-top: 12px;
}

.prompt-btn {
  padding: 8px 16px;
  font-size: 13px;
  border-radius: 6px;
  cursor: pointer;
  transition: background 0.2s;
}

.prompt-btn-secondary {
  background: #f5f5f5;
  color: #333;
  border: 1px solid #ddd;
}

.prompt-btn-secondary:hover {
  background: #e8e8e8;
}

.custom-prompt-banner {
  background: #fff3cd;
  border: 1px solid #ffc107;
  color: #856404;
  padding: 12px 16px;
  border-radius: 8px;
  margin-bottom: 16px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 12px;
}

.custom-prompt-banner.hidden {
  display: none;
}

.custom-prompt-banner span {
  font-size: 14px;
}

.toggle-prompt-btn {
  background: #856404;
  color: white;
  border: none;
  padding: 6px 12px;
  font-size: 12px;
  border-radius: 4px;
  cursor: pointer;
  white-space: nowrap;
}

.toggle-prompt-btn:hover {
  background: #6d5303;
}
  </style>
</head>
<body>
  <h1>Omit needless words</h1>
  <p class="subtitle">Paste your text below and let Claude identify words that can be removed without changing the meaning.</p>
  
  <div class="input-section">
    <label for="input-text">Your text</label>
    <textarea id="input-text" placeholder="Paste your text here..."></textarea>
  </div>

  <div class="options-row">
    <div class="option-group">
      <label for="model-select">Model</label>
      <select id="model-select">
        <option value="claude-haiku-4-5-20251001">Claude Haiku 4.5</option>
        <option value="claude-sonnet-4-5-20250929">Claude Sonnet 4.5</option>
        <option value="claude-opus-4-5-20251101">Claude Opus 4.5</option>
        <option value="claude-opus-4-7">Claude Opus 4.7</option>
      </select>
    </div>
  </div>

  <details class="prompt-editor" id="prompt-editor">
    <summary>System prompt</summary>
    <div class="prompt-editor-content">
      <textarea id="system-prompt" class="prompt-textarea"></textarea>
      <div class="prompt-buttons">
        <button type="button" class="prompt-btn prompt-btn-secondary" id="save-prompt-btn">Save as custom prompt</button>
        <button type="button" class="prompt-btn prompt-btn-secondary" id="reset-prompt-btn">Reset to default</button>
      </div>
    </div>
  </details>

  <div id="custom-prompt-banner" class="custom-prompt-banner hidden">
    <span id="prompt-banner-text">Running with a custom system prompt</span>
    <button type="button" class="toggle-prompt-btn" id="toggle-prompt-btn">Use default prompt</button>
  </div>

  <button id="analyze-btn">Analyze text</button>
  
  <div id="error" class="error" style="display: none;"></div>
  
  <div id="result-section" class="result-section">
    <div id="streaming-indicator" class="streaming-indicator hidden">
      <div class="pulse"></div>
      <span>Streaming response...</span>
    </div>
    <label>Result</label>
    <div id="result-box" class="result-box"></div>
    <div id="stats" class="stats hidden"></div>
  </div>

  <details id="debug-panel" class="debug-panel">
    <summary>Debug info</summary>
    <div class="debug-controls">
      <button type="button" id="clear-debug" class="debug-btn">Clear log</button>
      <label><input type="checkbox" id="auto-scroll" checked> Auto-scroll</label>
    </div>
    <div id="debug-log" class="debug-log"></div>
    <div class="debug-section">
      <strong>Raw accumulated text:</strong>
      <pre id="debug-raw-text" class="debug-raw"></pre>
    </div>
    <div class="debug-section">
      <strong>Last parsed event:</strong>
      <pre id="debug-last-event" class="debug-raw"></pre>
    </div>
    <div class="debug-section">
      <strong>Buffer state:</strong>
      <pre id="debug-buffer" class="debug-raw"></pre>
    </div>
    <div class="debug-section">
      <strong>Stream stats:</strong>
      <div id="debug-stats"></div>
    </div>
  </details>

<script type="module">
const inputText = document.getElementById('input-text');
const analyzeBtn = document.getElementById('analyze-btn');
const errorDiv = document.getElementById('error');
const resultSection = document.getElementById('result-section');
const resultBox = document.getElementById('result-box');
const stats = document.getElementById('stats');
const streamingIndicator = document.getElementById('streaming-indicator');
const modelSelect = document.getElementById('model-select');
const systemPromptTextarea = document.getElementById('system-prompt');
const savePromptBtn = document.getElementById('save-prompt-btn');
const resetPromptBtn = document.getElementById('reset-prompt-btn');
const customPromptBanner = document.getElementById('custom-prompt-banner');
const togglePromptBtn = document.getElementById('toggle-prompt-btn');
const promptBannerText = document.getElementById('prompt-banner-text');

// Default system prompt
const DEFAULT_PROMPT = `You are an editor applying Strunk & White's principle "Omit needless words."

Your task: Return the EXACT input text, but wrap words and phrases that could be omitted in <del></del> tags.

CRITICAL: Only mark words/phrases where the sentence remains grammatically correct AND means the same thing after removal. Never mark verbs, subjects, or words that carry meaning.

Good targets:
- Filler words: "very", "really", "just", "quite", "actually", "basically", "literally"
- Unnecessary "that" (only when grammatically optional)
- Wordy phrases where part can be cut: "in order to" (mark "in order"), "due to the fact that" (mark "the fact"), "at this point in time" (mark "point in")
- Redundant modifiers: "past history" (mark "past"), "future plans" (mark "future"), "end result" (mark "end")
- Filler phrases: "it is important to note that", "as a matter of fact"

NEVER mark:
- Verbs (like "using", "producing", "is", "are")
- Subjects or objects that carry meaning
- Words where removal changes the meaning or breaks grammar

Rules:
1. Preserve all newlines, punctuation, and spacing exactly
2. Return ONLY the marked-up text with no explanation

Input text:
\${text}

Output the text with <del></del> tags around omittable words and phrases:`;

// State for custom prompt
let useCustomPrompt = false;

// Check if there's a saved custom prompt
function hasCustomPrompt() {
  return !!localStorage.getItem('omit-needless-words-custom-prompt');
}

// Initialize prompt textarea and check for saved custom prompt
function initPromptEditor() {
  const savedCustomPrompt = localStorage.getItem('omit-needless-words-custom-prompt');
  const savedUseCustom = localStorage.getItem('omit-needless-words-use-custom') === 'true';

  if (savedCustomPrompt && savedUseCustom) {
    useCustomPrompt = true;
    systemPromptTextarea.value = savedCustomPrompt;
  } else {
    useCustomPrompt = false;
    systemPromptTextarea.value = DEFAULT_PROMPT;
  }
  updatePromptBanner();
}

function updatePromptBanner() {
  const savedCustomPrompt = localStorage.getItem('omit-needless-words-custom-prompt');

  if (savedCustomPrompt) {
    customPromptBanner.classList.remove('hidden');
    if (useCustomPrompt) {
      // Using custom prompt
      promptBannerText.textContent = 'Running with a custom system prompt';
      togglePromptBtn.textContent = 'Use default prompt';
    } else {
      // Using default but have a saved custom prompt available
      promptBannerText.textContent = 'Using default prompt (custom prompt saved)';
      togglePromptBtn.textContent = 'Use custom prompt';
    }
  } else {
    // No custom prompt saved
    customPromptBanner.classList.add('hidden');
  }

  // Update save button text
  updateSaveButtonText();
}

function updateSaveButtonText() {
  const savedCustomPrompt = localStorage.getItem('omit-needless-words-custom-prompt');
  if (savedCustomPrompt) {
    savePromptBtn.textContent = 'Update custom prompt';
  } else {
    savePromptBtn.textContent = 'Save as custom prompt';
  }
}

function getCurrentPrompt() {
  if (useCustomPrompt) {
    return localStorage.getItem('omit-needless-words-custom-prompt') || DEFAULT_PROMPT;
  }
  return DEFAULT_PROMPT;
}

savePromptBtn.addEventListener('click', () => {
  const promptText = systemPromptTextarea.value.trim();
  if (promptText) {
    // If saving the default prompt, clear the custom prompt instead
    if (promptText === DEFAULT_PROMPT.trim()) {
      localStorage.removeItem('omit-needless-words-custom-prompt');
      localStorage.setItem('omit-needless-words-use-custom', 'false');
      useCustomPrompt = false;
    } else {
      localStorage.setItem('omit-needless-words-custom-prompt', promptText);
      localStorage.setItem('omit-needless-words-use-custom', 'true');
      useCustomPrompt = true;
    }
    updatePromptBanner();
  }
});

resetPromptBtn.addEventListener('click', () => {
  systemPromptTextarea.value = DEFAULT_PROMPT;
});

togglePromptBtn.addEventListener('click', () => {
  const savedCustomPrompt = localStorage.getItem('omit-needless-words-custom-prompt');

  if (useCustomPrompt) {
    // Switch to default
    useCustomPrompt = false;
    localStorage.setItem('omit-needless-words-use-custom', 'false');
    systemPromptTextarea.value = DEFAULT_PROMPT;
  } else if (savedCustomPrompt) {
    // Switch to custom
    useCustomPrompt = true;
    localStorage.setItem('omit-needless-words-use-custom', 'true');
    systemPromptTextarea.value = savedCustomPrompt;
  }
  updatePromptBanner();
});

// Initialize on load
initPromptEditor();

// Get the API key from localStorage or prompt the user to enter it
function getApiKey() {
  let apiKey = localStorage.getItem("ANTHROPIC_API_KEY");
  if (!apiKey) {
    apiKey = prompt("Please enter your Anthropic API key:");
    if (apiKey) {
      localStorage.setItem("ANTHROPIC_API_KEY", apiKey);
    }
  }
  return apiKey;
}

// Debug elements
const debugLog = document.getElementById('debug-log');
const debugRawText = document.getElementById('debug-raw-text');
const debugLastEvent = document.getElementById('debug-last-event');
const debugBuffer = document.getElementById('debug-buffer');
const debugStats = document.getElementById('debug-stats');
const clearDebugBtn = document.getElementById('clear-debug');
const autoScrollCheckbox = document.getElementById('auto-scroll');

// Debug state
let streamStats = {
  chunksReceived: 0,
  bytesReceived: 0,
  eventsProcessed: 0,
  textDeltaEvents: 0,
  parseErrors: 0,
  totalTextLength: 0,
  startTime: null,
  lastChunkTime: null
};

function log(message, type = 'info') {
  const entry = document.createElement('div');
  entry.className = 'log-entry';
  const now = new Date();
  const timestamp = now.toLocaleTimeString() + '.' + String(now.getMilliseconds()).padStart(3, '0');
  entry.innerHTML = `<span class="timestamp">[${timestamp}]</span><span class="log-${type}">${escapeHtml(message)}</span>`;
  debugLog.appendChild(entry);
  
  if (autoScrollCheckbox.checked) {
    debugLog.scrollTop = debugLog.scrollHeight;
  }
}

function escapeHtml(text) {
  const div = document.createElement('div');
  div.textContent = text;
  return div.innerHTML;
}

function updateDebugStats() {
  const elapsed = streamStats.startTime ? ((streamStats.lastChunkTime || Date.now()) - streamStats.startTime) / 1000 : 0;
  const rate = elapsed > 0 ? (streamStats.bytesReceived / elapsed).toFixed(0) : 0;
  
  debugStats.innerHTML = `
    <div class="stat-item"><div class="stat-label">Chunks</div><div class="stat-value">${streamStats.chunksReceived}</div></div>
    <div class="stat-item"><div class="stat-label">Bytes</div><div class="stat-value">${streamStats.bytesReceived}</div></div>
    <div class="stat-item"><div class="stat-label">Events</div><div class="stat-value">${streamStats.eventsProcessed}</div></div>
    <div class="stat-item"><div class="stat-label">Text Deltas</div><div class="stat-value">${streamStats.textDeltaEvents}</div></div>
    <div class="stat-item"><div class="stat-label">Parse Errors</div><div class="stat-value">${streamStats.parseErrors}</div></div>
    <div class="stat-item"><div class="stat-label">Text Length</div><div class="stat-value">${streamStats.totalTextLength}</div></div>
    <div class="stat-item"><div class="stat-label">Elapsed</div><div class="stat-value">${elapsed.toFixed(1)}s</div></div>
    <div class="stat-item"><div class="stat-label">Rate</div><div class="stat-value">${rate} B/s</div></div>
  `;
}

function resetDebugStats() {
  streamStats = {
    chunksReceived: 0,
    bytesReceived: 0,
    eventsProcessed: 0,
    textDeltaEvents: 0,
    parseErrors: 0,
    totalTextLength: 0,
    startTime: null,
    lastChunkTime: null
  };
  updateDebugStats();
}

clearDebugBtn.addEventListener('click', () => {
  debugLog.innerHTML = '';
  debugRawText.textContent = '';
  debugLastEvent.textContent = '';
  debugBuffer.textContent = '';
  resetDebugStats();
});

analyzeBtn.addEventListener('click', async () => {
  const text = inputText.value.trim();

  if (!text) {
    showError('Please enter some text to analyze.');
    return;
  }

  const apiKey = getApiKey();
  if (!apiKey) {
    showError('API key not found. Please enter your Anthropic API key.');
    return;
  }

  // Clear previous state
  debugLog.innerHTML = '';
  resetDebugStats();
  
  log('Starting analysis...', 'info');
  log(`Input text length: ${text.length} chars, ~${text.split(/\s+/).length} words`, 'info');
  
  analyzeBtn.disabled = true;
  errorDiv.style.display = 'none';
  resultBox.innerHTML = '';
  stats.classList.add('hidden');
  resultSection.classList.add('visible');
  streamingIndicator.classList.remove('hidden');
  
  try {
    await analyzeTextStream(text, apiKey);
    updateStats(text);
    log('Stream completed successfully', 'success');
  } catch (err) {
    log(`ERROR: ${err.message}`, 'error');
    log(`Stack: ${err.stack}`, 'error');
    showError('Error analyzing text: ' + err.message);
  } finally {
    analyzeBtn.disabled = false;
    streamingIndicator.classList.add('hidden');
    updateDebugStats();
  }
});

async function analyzeTextStream(text, apiKey) {
  // Get the current prompt template and substitute the text
  const promptTemplate = getCurrentPrompt();
  // Use a function to avoid special replacement patterns ($&, $', etc.) being interpreted
  const prompt = promptTemplate.replace('${text}', () => text);

  // Get the selected model
  const selectedModel = modelSelect.value;

  log(`Using model: ${selectedModel}`, 'info');
  log(`Using ${useCustomPrompt ? 'custom' : 'default'} prompt`, 'info');
  log('Sending API request...', 'info');
  streamStats.startTime = Date.now();

  const response = await fetch("https://api.anthropic.com/v1/messages", {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
      "x-api-key": apiKey,
      "anthropic-version": "2023-06-01",
      "anthropic-dangerous-direct-browser-access": "true"
    },
    body: JSON.stringify({
      model: selectedModel,
      max_tokens: 4000,
      stream: true,
      messages: [
        { role: "user", content: prompt }
      ]
    })
  });

  log(`Response status: ${response.status} ${response.statusText}`, response.ok ? 'success' : 'error');

  if (!response.ok) {
    const errorText = await response.text();
    log(`Error response body: ${errorText}`, 'error');
    throw new Error(`API request failed: ${response.status} - ${errorText}`);
  }

  const reader = response.body.getReader();
  const decoder = new TextDecoder();
  let buffer = '';
  let fullText = '';

  while (true) {
    const { done, value } = await reader.read();
    if (done) break;

    streamStats.chunksReceived++;
    streamStats.lastChunkTime = Date.now();
    const chunk = decoder.decode(value, { stream: true });
    streamStats.bytesReceived += chunk.length;
    buffer += chunk;
    debugBuffer.textContent = buffer.slice(-500);

    const lines = buffer.split('\n');
    buffer = lines.pop() || '';

    for (const line of lines) {
      if (line.startsWith('data: ')) {
        const data = line.slice(6);
        if (data === '[DONE]') continue;

        try {
          const event = JSON.parse(data);
          streamStats.eventsProcessed++;
          debugLastEvent.textContent = JSON.stringify(event, null, 2);

          if (event.type === 'content_block_delta' && event.delta?.type === 'text_delta') {
            streamStats.textDeltaEvents++;
            const deltaText = event.delta.text;
            fullText += deltaText;
            streamStats.totalTextLength = fullText.length;
            debugRawText.textContent = fullText;
            renderText(fullText);
            log(`Text delta: +${deltaText.length} chars`, 'data');
          }
        } catch (e) {
          streamStats.parseErrors++;
          log(`Parse error: ${e.message}`, 'warning');
        }
      }
    }
    updateDebugStats();
  }

  log(`Stream complete: ${fullText.length} chars total`, 'success');
}

function renderText(text) {
  // Sanitize text but preserve del tags and newlines
  const sanitized = text
    .replace(/<(?!\/?del\b)[^>]*>/g, '') // Remove all tags except <del> and </del>
    .replace(/\n/g, '<br>'); // Convert newlines to <br>
  
  resultBox.innerHTML = sanitized;
}

function updateStats(originalText) {
  const delElements = resultBox.querySelectorAll('del');
  // Count actual words inside all <del> tags, not just the number of tags
  let omittedWords = 0;
  delElements.forEach(el => {
    const words = el.textContent.split(/\s+/).filter(w => w.length > 0);
    omittedWords += words.length;
  });
  const originalWordCount = originalText.split(/\s+/).filter(w => w.length > 0).length;
  const percentage = originalWordCount > 0 ? ((omittedWords / originalWordCount) * 100).toFixed(1) : 0;

  stats.innerHTML = `<strong>${omittedWords}</strong> word${omittedWords !== 1 ? 's' : ''} marked for omission out of <strong>${originalWordCount}</strong> total words (${percentage}% reduction)`;
  stats.classList.remove('hidden');

  log(`Final stats: ${omittedWords} words marked for omission out of ${originalWordCount} total`, 'success');
}

function showError(message) {
  errorDiv.textContent = message;
  errorDiv.style.display = 'block';
  resultSection.classList.remove('visible');
}
</script>
</body>
</html>
````

## cleanup-claude-code-paste, 2026

Development history from the colophon page:

````text
Development history (1 commit)
787cb39
April 05, 2026 19:55
Add cleanup-claude-code-paste tool ( #264 )
> Build cleanup-claude-code-paste.html
>
> It lets you paste in text like this (note all the whitespace):
> ```
> ❯ Add a -r/--redact option which asks for user approval (after telling it how many replacements will happen and in
> which files and which lines - standard output basically) and then rewrites the files in that folder to replace all
> matched secrets with REDACTED. Run tests with 'uv run pytest' and use red/green TDD
> ```
> And removes newlines (unless obvious paragraph breaks) and eliminates all that messy whitespace and gets rid of that `❯ ` character as well.
## Summary
Add a new HTML utility tool that cleans up terminal output from Claude Code, removing prompts and fixing formatting issues.
## Changes
- New `cleanup-claude-code-paste.html` file with a single-page web application that:
- Accepts pasted terminal output as input
- Removes leading `❯` prompts from each line
- Fixes wrapped-line whitespace by joining lines within paragraphs
- Collapses multiple consecutive spaces into single spaces
- Preserves paragraph breaks (blank lines)
- Provides a copy-to-clipboard button for the cleaned output
- Includes responsive styling with a clean, minimal UI
## Implementation Details
- Real-time cleanup as user types (input event listener)
- Paragraph-aware text joining: lines are grouped by blank lines, then joined with spaces within each paragraph
- Whitespace normalization using regex to handle both prompt removal and space collapsing
- Visual feedback with a "Copied!" message that auto-hides after 1.5 seconds
- Monospace font for input/output to preserve code formatting
- Mobile-friendly responsive design with max-width container
https://claude.ai/code/session_01NJkBQDn5Dw2tGTrJXo8AbE
````

The tool, `cleanup-claude-code-paste.html`:

````html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Cleanup Claude Code Paste</title>
  <style>
* {
  box-sizing: border-box;
}

body {
  font-family: Helvetica, Arial, sans-serif;
  max-width: 800px;
  margin: 0 auto;
  padding: 20px;
  line-height: 1.5;
}

h1 {
  margin-bottom: 5px;
}

p.description {
  color: #666;
  margin-top: 0;
  margin-bottom: 20px;
}

textarea {
  width: 100%;
  height: 200px;
  padding: 12px;
  border: 1px solid #ccc;
  border-radius: 4px;
  margin-bottom: 15px;
  font-size: 16px;
  font-family: monospace;
}

.output-container {
  margin-top: 10px;
  position: relative;
}

.output-container pre {
  background: #f5f5f5;
  border: 1px solid #ddd;
  border-radius: 4px;
  padding: 12px;
  white-space: pre-wrap;
  word-wrap: break-word;
  font-size: 16px;
  min-height: 50px;
}

button {
  background-color: #4285f4;
  color: white;
  border: none;
  padding: 10px 20px;
  border-radius: 4px;
  cursor: pointer;
  font-size: 16px;
  margin-right: 8px;
}

button:hover {
  background-color: #3367d6;
}

.copied {
  color: #2e7d32;
  font-weight: bold;
  margin-left: 8px;
  display: none;
}
  </style>
</head>
<body>
  <h1>Cleanup Claude Code Paste</h1>
  <p class="description">Paste terminal output to remove the ❯ prompt, fix wrapped-line whitespace, and join lines into clean text.</p>

  <textarea id="input" placeholder="Paste your Claude Code terminal text here..." autofocus></textarea>

  <div class="output-container">
    <strong>Cleaned output:</strong>
    <pre id="output"></pre>
    <button id="copyBtn" style="margin-top: 10px;">Copy to clipboard</button>
    <span class="copied" id="copiedMsg">Copied!</span>
  </div>

  <script>
const input = document.getElementById('input');
const output = document.getElementById('output');
const copyBtn = document.getElementById('copyBtn');
const copiedMsg = document.getElementById('copiedMsg');

function cleanup(text) {
  // Remove leading ❯ prompt (with optional space)
  text = text.replace(/^❯\s*/gm, '');

  // Split into lines
  const lines = text.split('\n');

  // Group lines into paragraphs. A blank (or whitespace-only) line
  // signals a paragraph break.
  const paragraphs = [];
  let current = [];

  for (const line of lines) {
    if (line.trim() === '') {
      if (current.length) {
        paragraphs.push(current);
        current = [];
      }
    } else {
      current.push(line.trim());
    }
  }
  if (current.length) {
    paragraphs.push(current);
  }

  // Join lines within each paragraph with a single space,
  // then collapse any runs of whitespace
  return paragraphs
    .map(p => p.join(' ').replace(/\s{2,}/g, ' '))
    .join('\n\n');
}

input.addEventListener('input', () => {
  output.textContent = cleanup(input.value);
});

copyBtn.addEventListener('click', () => {
  const text = output.textContent;
  if (!text) return;
  navigator.clipboard.writeText(text).then(() => {
    copiedMsg.style.display = 'inline';
    setTimeout(() => { copiedMsg.style.display = 'none'; }, 1500);
  });
});
  </script>
</body>
</html>
````

