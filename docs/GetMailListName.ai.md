+++
title = "GetMailListName"
api_version = "101051"
category = "General"
+++

# GetMailListName

Returns the name of a mail list at the specified index.

## Signature

```lua
GetMailListName(*luaindex* _mailListIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| mailListIndex | luaindex | The index of the mail list. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| mailListName | string | The name of the mail list. |

## Example

```lua
local numMailLists = GetNumMailLists()
for mailListIndex = 1, numMailLists do
    local name = GetMailListName(mailListIndex)
end
