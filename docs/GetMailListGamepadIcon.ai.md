+++
title = "GetMailListGamepadIcon"
api_version = "101051"
category = "General"
+++

# GetMailListGamepadIcon

Returns the gamepad icon texture name for a specific mail list index.

## Signature

```lua
GetMailListGamepadIcon(*luaindex* _mailListIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| mailListIndex | luaindex | The index of the mail list. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| gamepadIcon | textureName | The texture name of the icon for the mail list. |

## Example

```lua
local mailLists = ZO_LoreLibrary_GetSortedMailLists()
for index, mailList in ipairs(mailLists) do
    if mailList.total > 0 then
        local icon = GetMailListGamepadIcon(mailList.mailListIndex)
        local entryData = ZO_GamepadEntryData:New(mailList.name, icon)
    end
end
