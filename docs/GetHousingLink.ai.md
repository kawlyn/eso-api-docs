+++
title = "GetHousingLink"
api_version = "101051"
category = "General"
+++

# GetHousingLink

Generates a link string for a housing listing based on the house ID, owner display name, and link style.

## Signature

```lua
GetHousingLink(integer houseId, string ownerDisplayName, [LinkStyle|#LinkStyle] linkStyle)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| houseId | integer | The ID of the house. |
| ownerDisplayName | string | The display name of the house owner. |
| linkStyle | [LinkStyle|#LinkStyle] | The style to use for the link. (Optional) |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| link | string | The generated housing link string. |

## Example

```lua
local houseId = 12345
local ownerDisplayName = "PlayerName"
local link = GetHousingLink(houseId, ownerDisplayName, LINK_STYLE_BRACKETS)
ZO_LinkHandler_InsertLink(link)
