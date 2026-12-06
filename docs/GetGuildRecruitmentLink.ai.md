+++
title = "GetGuildRecruitmentLink"
api_version = "101051"
category = "Guilds"
+++

# GetGuildRecruitmentLink

Returns a recruitment link string for the specified guild and link style.

## Signature

```lua
GetGuildRecruitmentLink(integer guildId, LinkStyle linkStyle)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The ID of the guild. |
| linkStyle | LinkStyle | The style of the link. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| link | string | The recruitment link string. |

## Example

```lua
local link = GetGuildRecruitmentLink(12345, LINK_STYLE_BRACKETS)
