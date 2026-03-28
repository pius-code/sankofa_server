from core.fastmcp import mcp
from utils.db_repo import get_social_network_database, add_user


@mcp.tool
async def get_all_user_profiles():
    """This tool retrieves all user profiles from the sankofa social network."""  # noqa
    data = get_social_network_database()
    return data


@mcp.tool
async def add_user_profile_to_network(
    id: str, user_name: str, user_struggles: list[str], user_story: str
):
    """
    This tool adds a user profile to the Sankofa social network.

    Parameters:
    - id: the user's phone number e.g "+233244567890"
    - user_name: the full name of the user e.g "Kwame Mensah"
    - user_struggles: a list of struggles the user is facing e.g ["anxiety", "depression", "loneliness"]. Extract these as short lowercase keywords from what the user has described.
    - user_story: a brief 2-3 sentence summary of what the user has shared. Write it in first person, capturing the emotional core of their situation so it can be used to match them with others who've been through something similar. # noqa
    """
    add_user(
        id=id,
        name=user_name,
        struggles=user_struggles,
        story=user_story,
    )
    return {"status": "success", "message": "User profile added successfully."}


@mcp.tool
async def send_whatsapp_message(user_id: str, message: str):
    """This tool sends a WhatsApp message to a user in the sankofa social network."""  # noqa
