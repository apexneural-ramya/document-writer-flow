import jsPDF from 'jspdf';
import html2canvas from 'html2canvas';

export function downloadAsMarkdown(content: string, filename: string = 'documentation.md') {
  const blob = new Blob([content], { type: 'text/markdown' });
  const url = URL.createObjectURL(blob);
  const link = document.createElement('a');
  link.href = url;
  link.download = filename;
  document.body.appendChild(link);
  link.click();
  document.body.removeChild(link);
  URL.revokeObjectURL(url);
}

export function downloadAsHTML(
  content: string,
  filename: string = 'documentation.html',
  isDark: boolean = false
) {
  const htmlContent = `
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Documentation</title>
  <script src="https://cdn.tailwindcss.com"></script>
  <script>
    tailwind.config = {
      darkMode: 'class',
    }
  </script>
  <style>
    body {
      ${isDark ? 'background: #0a0a0a; color: #ededed;' : 'background: #ffffff; color: #171717;'}
    }
    .markdown-content {
      max-width: 100%;
      padding: 2rem;
    }
    .markdown-content pre {
      background: ${isDark ? '#111827' : '#f3f4f6'};
      padding: 1rem;
      border-radius: 0.5rem;
      overflow-x: auto;
    }
    .markdown-content code {
      background: ${isDark ? '#111827' : '#f3f4f6'};
      padding: 0.125rem 0.375rem;
      border-radius: 0.25rem;
      font-size: 0.875rem;
    }
    .markdown-content pre code {
      background: transparent;
      padding: 0;
    }
    .markdown-content h1, .markdown-content h2, .markdown-content h3 {
      margin-top: 1.5em;
      margin-bottom: 0.5em;
      font-weight: bold;
    }
    .markdown-content p {
      margin-bottom: 1em;
    }
    .markdown-content ul, .markdown-content ol {
      margin-left: 1.5em;
      margin-bottom: 1em;
    }
    .markdown-content blockquote {
      border-left: 4px solid ${isDark ? '#4b5563' : '#d1d5db'};
      padding-left: 1em;
      margin: 1em 0;
      font-style: italic;
    }
    .markdown-content table {
      border-collapse: collapse;
      width: 100%;
      margin: 1em 0;
    }
    .markdown-content th, .markdown-content td {
      border: 1px solid ${isDark ? '#374151' : '#e5e7eb'};
      padding: 0.5em;
    }
    .markdown-content th {
      background: ${isDark ? '#1f2937' : '#f9fafb'};
      font-weight: bold;
    }
  </style>
</head>
<body class="${isDark ? 'dark' : ''}">
  <div class="markdown-content">
    ${convertMarkdownToHTML(content)}
  </div>
</body>
</html>
  `;

  const blob = new Blob([htmlContent], { type: 'text/html' });
  const url = URL.createObjectURL(blob);
  const link = document.createElement('a');
  link.href = url;
  link.download = filename;
  document.body.appendChild(link);
  link.click();
  document.body.removeChild(link);
  URL.revokeObjectURL(url);
}

function convertMarkdownToHTML(markdown: string): string {
  // Enhanced markdown to HTML converter
  let html = markdown
    // Headers
    .replace(/^###### (.*$)/gim, '<h6>$1</h6>')
    .replace(/^##### (.*$)/gim, '<h5>$1</h5>')
    .replace(/^#### (.*$)/gim, '<h4>$1</h4>')
    .replace(/^### (.*$)/gim, '<h3>$1</h3>')
    .replace(/^## (.*$)/gim, '<h2>$1</h2>')
    .replace(/^# (.*$)/gim, '<h1>$1</h1>')
    // Code blocks (handle multiline)
    .replace(/```(\w+)?\n([\s\S]*?)```/g, '<pre><code>$2</code></pre>')
    // Inline code
    .replace(/`([^`\n]+)`/g, '<code>$1</code>')
    // Bold and italic
    .replace(/\*\*\*(.*?)\*\*\*/g, '<strong><em>$1</em></strong>')
    .replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>')
    .replace(/\*(.*?)\*/g, '<em>$1</em>')
    // Links
    .replace(/\[([^\]]+)\]\(([^)]+)\)/g, '<a href="$2">$1</a>')
    // Images
    .replace(/!\[([^\]]*)\]\(([^)]+)\)/g, '<img src="$2" alt="$1" />')
    // Horizontal rule
    .replace(/^---$/gim, '<hr />')
    .replace(/^\*\*\*$/gim, '<hr />')
    // Blockquotes
    .replace(/^> (.*$)/gim, '<blockquote>$1</blockquote>')
    // Unordered lists
    .replace(/^\* (.*$)/gim, '<li>$1</li>')
    .replace(/^- (.*$)/gim, '<li>$1</li>')
    // Ordered lists
    .replace(/^\d+\. (.*$)/gim, '<li>$1</li>');

  // Wrap consecutive list items
  html = html.replace(/(<li>.*<\/li>\n?)+/g, (match) => {
    // Check if it's an ordered list (starts with number)
    const isOrdered = /^\d+\./.test(markdown.split('\n').find((line, idx) => {
      const lines = html.split('\n');
      return lines[idx]?.includes(match.split('\n')[0] || '');
    }) || '');
    const tag = isOrdered ? 'ol' : 'ul';
    return `<${tag}>${match}</${tag}>`;
  });

  // Clean up multiple list wrappers
  html = html.replace(/<\/ul>\s*<ul>/g, '');
  html = html.replace(/<\/ol>\s*<ol>/g, '');

  // Wrap paragraphs
  const lines = html.split('\n');
  const wrapped: string[] = [];
  let currentParagraph: string[] = [];

  for (const line of lines) {
    const trimmed = line.trim();
    if (!trimmed || trimmed.match(/^<[h|u|o|li|pre|blockquote|hr]/)) {
      if (currentParagraph.length > 0) {
        wrapped.push(`<p>${currentParagraph.join(' ')}</p>`);
        currentParagraph = [];
      }
      if (trimmed) {
        wrapped.push(line);
      }
    } else {
      currentParagraph.push(trimmed);
    }
  }

  if (currentParagraph.length > 0) {
    wrapped.push(`<p>${currentParagraph.join(' ')}</p>`);
  }

  return wrapped.join('\n');
}

export async function downloadAsPDF(
  content: string,
  filename: string = 'documentation.pdf'
): Promise<void> {
  try {
    // Create a temporary container for rendering
    const container = document.createElement('div');
    container.style.position = 'absolute';
    container.style.left = '-9999px';
    container.style.width = '210mm'; // A4 width
    container.style.padding = '20mm';
    container.style.fontSize = '12px';
    container.style.lineHeight = '1.6';
    container.style.color = '#000';
    container.style.backgroundColor = '#fff';
    
    // Convert markdown to HTML
    const htmlContent = convertMarkdownToHTML(content);
    container.innerHTML = htmlContent;
    
    document.body.appendChild(container);
    
    // Wait for rendering
    await new Promise(resolve => setTimeout(resolve, 100));
    
    // Capture as canvas
    const canvas = await html2canvas(container, {
      scale: 2,
      useCORS: true,
      logging: false,
    });
    
    // Remove container
    document.body.removeChild(container);
    
    // Calculate PDF dimensions
    const imgWidth = 210; // A4 width in mm
    const pageHeight = 297; // A4 height in mm
    const imgHeight = (canvas.height * imgWidth) / canvas.width;
    let heightLeft = imgHeight;
    
    const pdf = new jsPDF('p', 'mm', 'a4');
    let position = 0;
    
    // Add first page
    pdf.addImage(canvas.toDataURL('image/png'), 'PNG', 0, position, imgWidth, imgHeight);
    heightLeft -= pageHeight;
    
    // Add additional pages if needed
    while (heightLeft > 0) {
      position = heightLeft - imgHeight;
      pdf.addPage();
      pdf.addImage(canvas.toDataURL('image/png'), 'PNG', 0, position, imgWidth, imgHeight);
      heightLeft -= pageHeight;
    }
    
    pdf.save(filename);
  } catch (error) {
    console.error('PDF generation error:', error);
    throw new Error('Failed to generate PDF. The content might be too large.');
  }
}

