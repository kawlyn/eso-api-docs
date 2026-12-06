+++
title = "IsLocalMailboxFull"
api_version = "101051"
category = "General"
+++

# IsLocalMailboxFull

Determines whether the local mailbox for a specific category is full.

## Signature

```lua
IsLocalMailboxFull(category)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| category | MailCategory | The specific mailbox category to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isFull | bool | True if the mailbox is full, false otherwise. |

## Example

```lua
local anyInboxFull = false
for category = MAIL_CATEGORY_ITERATION_BEGIN, MAIL_CATEGORY_ITERATION_END do
    if IsLocalMailboxFull(category) then
        anyInboxFull = true
        break
    end
end
