+++
title = "SetGuildRecruitmentHeaderMessage"
api_version = "101051"
category = "Guilds"
+++

# SetGuildRecruitmentHeaderMessage

Sets the header message displayed for a specific guild's recruitment listing.

## Signature

```lua
SetGuildRecruitmentHeaderMessage(*integer* _guildId_, *string* _headerMessage_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | None |
| headerMessage | string | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| response | [UpdateGuildMetaDataResponse|#UpdateGuildMetaDataResponse] | None |

## Example

```lua
SetGuildRecruitmentHeaderMessage(1, "Recruitment Header")
