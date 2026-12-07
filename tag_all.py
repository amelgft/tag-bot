import utilities
import asyncio

async def tag_all(message):
    # get group id
    chat_id = message.chat_id
    
    # get group users
    group_users = utilities.client.iter_participants(chat_id)
    max_length_per_message = 4080  # telegram allow arround 4080 chars per message
    batch = []
    user_count = 1

    async for user in group_users:
        if user.bot:
            continue # if the user is a bot pass to next iteration
        if user.username:
            tag = f'{user_count}- @{user.username}' # get username
        elif user.first_name:
            # user user id + user firstname
            tag = f'{user_count}- <a href="tg://user?id={user.id}">{user.first_name}</a>'
        else:
            continue

        user_count += 1
        
        # add user to 
        batch.append(tag)
        
        # check if the message length exceeds Telegram max message length
        if sum(len(line) for line in batch) + len(batch) > max_length_per_message:
            # send message
            await message.reply("\n".join(batch), parse_mode="html")
            # wait until message is sent
            await asyncio.sleep(2)
            # re-initialize the message batch to tag the rest of the users
            batch = []
            
    # send the last message batch if exists
    if batch:
        await message.reply("\n".join(batch), parse_mode="html")


