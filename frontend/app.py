import streamlit as st
import requests

BACKEND_URL = "https://accurate-perfection-production-682c.up.railway.app/chat"

# Custom CSS for polished look with dark mode support
st.markdown("""
<style>
/* Light mode styles */
[data-theme="light"] body {
    background-color: #f8f9fa;
    color: #2c3e50;
}
[data-theme="light"] .stApp {
    background-color: #f8f9fa;
}
[data-theme="light"] .stChatMessage.user {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    color: white;
}
[data-theme="light"] .stChatMessage.assistant {
    background-color: white;
    color: #2c3e50;
    border: 1px solid #e9ecef;
}

/* Dark mode styles */
[data-theme="dark"] body {
    background-color: #0e1117;
    color: #fafafa;
}
[data-theme="dark"] .stApp {
    background-color: #0e1117;
}
[data-theme="dark"] .stTitle {
    color: #fafafa;
}
[data-theme="dark"] .stMarkdown {
    color: #fafafa;
}
[data-theme="dark"] .stChatMessage.user {
    background: linear-gradient(135deg, #4c63d2 0%, #6b46c1 100%);
    color: white;
}
[data-theme="dark"] .stChatMessage.assistant {
    background-color: #1a1a1a;
    color: #fafafa;
    border: 1px solid #333;
}
[data-theme="dark"] .stTextInput input {
    background-color: #262730;
    color: #fafafa;
    border-color: #444;
}
[data-theme="dark"] .stTextInput input:focus {
    border-color: #4c63d2;
    box-shadow: 0 0 0 3px rgba(76, 99, 210, 0.2);
}

/* Common styles for both themes */
body {
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
}
.main .block-container {
    padding: 2rem;
    max-width: 800px;
    margin: 0 auto;
}
.stTitle {
    font-weight: 700;
    text-align: center;
    margin-bottom: 2rem;
}
.stChatMessage {
    border-radius: 15px;
    padding: 15px;
    margin-bottom: 15px;
    box-shadow: 0 2px 4px rgba(0,0,0,0.1);
}
.stChatMessage.user {
    margin-left: 20%;
}
.stChatMessage.assistant {
    margin-right: 20%;
}
.stTextInput input {
    border-radius: 25px;
    border: 2px solid;
    padding: 12px 20px;
    font-size: 16px;
    transition: border-color 0.3s ease;
}
.stSpinner {
    text-align: center;
}
</style>
""", unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.title("📁 Drive Assistant")
    st.markdown("---")
    st.markdown("### 🚀 Features")
    st.markdown("• Natural language search")
    st.markdown("• Smart file type detection")
    st.markdown("• Direct Google Drive links")
    st.markdown("• Real-time results")
    st.markdown("---")
    st.markdown("### 💡 Tips")
    st.markdown("Try queries like:")
    st.markdown("• 'recent PDFs'")
    st.markdown("• 'images from last month'")
    st.markdown("• 'spreadsheets with budget'")

# Main content
st.title("🔍 AI Google Drive Search")
st.markdown("Discover your files instantly with natural language queries")

# Chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# User input
user_input = st.chat_input("Ask me to find your files...")

if user_input:
    # Add user message
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)

    # Send request with loading indicator
    with st.spinner("🔍 Searching your Drive..."):
        # Prepare conversation history (excluding current message)
        history = st.session_state.messages[:-1] if len(st.session_state.messages) > 1 else []
        
        try:
            response = requests.post(BACKEND_URL, json={
                "message": user_input,
                "history": history
            }, timeout=30)
            
            if response.status_code != 200:
                data = {"error": f"Server returned status code {response.status_code}"}
            else:
                data = response.json()
        except requests.exceptions.RequestException as e:
            data = {"error": f"Network error: {str(e)}"}
        except ValueError as e:
            data = {"error": f"Invalid response format: {str(e)}"}

    # Build assistant response
    if "error" in data:
        assistant_response = f"❌ **Oops!** Something went wrong:\n\n`{data['error']}`\n\nPlease try again or check your query."
    elif "total_results" not in data:
        # Handle unexpected response structure
        assistant_response = f"❌ **Unexpected response from server**\n\nReceived: `{data}`\n\nPlease try again or contact support."
    else:
        total = data["total_results"]
        if total == 0:
            assistant_response = "🤔 **No matches found**\n\nTry using different keywords or broader search terms. For example:\n• 'documents' instead of 'reports'\n• 'images' instead of 'photos'"
        else:
            assistant_response = f"🎉 **Found {total} file{'s' if total > 1 else ''}!**\n\n"
            for file in data["files"]:
                file_type = file["mimeType"]
                if "pdf" in file_type:
                    emoji = "📄"
                elif "image" in file_type:
                    emoji = "🖼️"
                elif "spreadsheet" in file_type:
                    emoji = "📊"
                elif "presentation" in file_type:
                    emoji = "📽️"
                else:
                    emoji = "📁"
                
                assistant_response += f"### {emoji} {file['name']}\n"
                assistant_response += f"📅 **Modified:** {file['modifiedTime']}\n"
                assistant_response += f"🔗 [Open in Drive]({file['webViewLink']})\n\n---\n\n"

    # Add assistant message
    st.session_state.messages.append({"role": "assistant", "content": assistant_response})
    with st.chat_message("assistant"):
        st.markdown(assistant_response)