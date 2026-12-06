+++
title = "SendPledgeOfMaraResponse"
api_version = "101051"
category = "General"
+++

# SendPledgeOfMaraResponse

Sends a response to a Pledge of Mara interaction.

## Signature

```lua
SendPledgeOfMaraResponse(*[PledgeOfMaraResponse|#PledgeOfMaraResponse]* _response_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| response | [PledgeOfMaraResponse|#PledgeOfMaraResponse] | The type of response to send. Call sites use `PLEDGE_OF_MARA_RESPONSE_ACCEPT` or `PLEDGE_OF_MARA_RESPONSE_DECLINE`. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
SendPledgeOfMaraResponse(PLEDGE_OF_MARA_RESPONSE_ACCEPT)
