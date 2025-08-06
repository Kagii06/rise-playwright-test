from data.events.eventdata import generate_event_data

@pytest.mark.asyncio
async def test_create_event(page: Page):
    event_data = generate_event_data()
    # Sử dụng event_data trong test
    await events_page.fill_event_form(page, events_page.today_str, events_page.today_formatted, event_data)
    ...
