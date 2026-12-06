+++
title = "GetMailListType"
api_version = "101051"
category = "General"
+++

# GetMailListType

Returns the type of a specific mail list based on the provided index.

## Signature

```lua
GetMailListType(*luaindex* _mailListIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| mailListIndex | luaindex | The index of the mail list to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| mailListType | [SystemMailListType|#SystemMailListType] | The type of the specified mail list. |

## Example

```lua
local numMailLists = GetNumMailLists()
for mailListIndex = 1, numMailLists do
    local type = GetMailListType(mailListIndex)
    print("Mail list type: " .. type)
end
