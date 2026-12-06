+++
title = "SetGuildRecruitmentRecruitmentMessage"
api_version = "101051"
category = "Guilds"
+++

# SetGuildRecruitmentRecruitmentMessage

Sets the recruitment message for a specific guild.

## Signature

```lua
SetGuildRecruitmentRecruitmentMessage(*integer* _guildId_, *string* _recruitmentMessage_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The ID of the guild. |
| recruitmentMessage | string | The new recruitment message text. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| response | [UpdateGuildMetaDataResponse|#UpdateGuildMetaDataResponse] | The result of the update operation. |

## Example

```lua
SetGuildRecruitmentRecruitmentMessage(12345, "We are recruiting!")
