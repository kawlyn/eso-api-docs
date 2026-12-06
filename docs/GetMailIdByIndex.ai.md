+++
title = "GetMailIdByIndex"
api_version = "101051"
category = "General"
+++

# GetMailIdByIndex

Returns the unique identifier for a mail item at a specific index within a specified category.

## Signature

```lua
GetMailIdByIndex(*[MailCategory|#MailCategory]* _category_, *luaindex* _index_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| category | MailCategory | The category of mail items to search within. |
| index | luaindex | The index of the mail item within the specified category. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| mailId | id64 | The unique identifier for the mail item. |

## Example

```lua
local category = MAIL_CATEGORY_INBOX
local numMailItems = GetNumMailItemsByCategory(category)

for index = 1, numMailItems do
    local mailId = GetMailIdByIndex(category, index)
    -- Process mailId
end
