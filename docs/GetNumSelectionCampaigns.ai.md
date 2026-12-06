+++
title = "GetNumSelectionCampaigns"
api_version = "101051"
category = "General"
+++

# GetNumSelectionCampaigns

Returns the number of campaigns currently selected by the player.

## Signature

```lua
GetNumSelectionCampaigns()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| campaignCount | integer | The number of campaigns currently selected by the player. |

## Example

```lua
for selectionIndex = 1, GetNumSelectionCampaigns() do
    local campaignId = GetSelectionCampaignId(selectionIndex)
end
