+++
title = "GetSpectacleEventPhaseStartedAnnouncementInfo"
api_version = "101051"
category = "General"
+++

# GetSpectacleEventPhaseStartedAnnouncementInfo

Retrieves the broadcast message and sound ID for a specific spectacle event phase to display a center screen announcement.

## Signature

```lua
GetSpectacleEventPhaseStartedAnnouncementInfo(*integer* _activeSpectacleEventId_, *integer* _activeSpectacleEventPhaseId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| activeSpectacleEventId | integer | The ID of the active spectacle event. |
| activeSpectacleEventPhaseId | integer | The ID of the specific phase within the spectacle event. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| broadcastMessage | string | The text message to display. |
| soundId | string | The sound ID to play. |

## Example

```lua
local broadcastMessage, soundId = GetSpectacleEventPhaseStartedAnnouncementInfo(spectacleEventId, spectacleEventPhaseId)
if broadcastMessage ~= "" then
    local messageParams = CENTER_SCREEN_ANNOUNCE:CreateMessageParams(CSA_CATEGORY_SMALL_TEXT)
    messageParams:SetText(string.format("|cffff00%s|r", broadcastMessage))
    messageParams:SetCSAType(CENTER_SCREEN_ANNOUNCE_TYPE_SYSTEM_BROADCAST)
end
