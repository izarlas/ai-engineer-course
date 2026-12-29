from IPython.display import Markdown, display


def display_stream_response(stream_response):
    response = ""
    display_handle = display(Markdown(response), display_id=True)
    for chunk in stream_response:
        if chunk.choices:
            response += chunk.choices[0].delta.content or ""
            display_handle.update(Markdown(response))

    return response
