+++
title = "GetNumUnlockedMailsInMailList"
api_version = "101051"
category = "General"
+++

# GetNumUnlockedMailsInMailList

Returns the number of unlocked mails and the total number of mails in a specified mail list.

## Signature

```lua
GetNumUnlockedMailsInMailList(*luaindex* _mailListIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| mailListIndex | luaindex | The index of the mail list to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numUnlocked | integer | The number of unlocked mails in the specified mail list. |
| max | integer | The total number of mails in the specified mail list. |

## Example

```lua
local mailListIndex = 1
local numUnlocked, max = GetNumUnlockedMailsInMailList(mailListIndex)
for i = 1, numUnlocked do
    -- Process unlocked mail
end
