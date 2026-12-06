+++
title = "RequestOpenMailbox"
api_version = "101051"
category = "General"
+++

# RequestOpenMailbox

Triggers the mailbox UI to open when the mail interaction fragment is shown.

## Signature

```lua
RequestOpenMailbox()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
function ZO_MailInteractionFragment:Show()
    RequestOpenMailbox()
    self:OnShown()
end
