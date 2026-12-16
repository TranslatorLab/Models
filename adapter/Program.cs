using System.Net;
using System.Text.Json;
using TranslatorLab.Adapters;

// Offline contract tests. No accounts or API calls.
using var fake=new Fake();
using var client=new HttpClient(fake);
var adapter=new ChatAdapter("http://127.0.0.1:11434/v1","test","example-value",1,client);
if(await adapter.TranslateAsync("Hello","en","ja",default)!="こんにちは")throw new Exception("Wrong output");
try {await adapter.TranslateAsync("Hello","en","ja",default);throw new Exception("Cap missed");}
catch(InvalidOperationException) {}
try {new ChatAdapter("http://example.org","test","",1);throw new Exception("Insecure host");}
catch(ArgumentException){}
if(fake.Count!=1)throw new Exception("Unexpected network calls");
Console.WriteLine("Adapter contract OK");

sealed class Fake:HttpMessageHandler
{
    public int Count;
    protected override async Task<HttpResponseMessage> SendAsync(HttpRequestMessage message,CancellationToken token)
    {
        Count++;
        if(message.RequestUri?.AbsolutePath!="/v1/chat/completions" || message.Headers.Authorization?.Scheme!="Bearer")
            throw new Exception("Invalid request");
        var body=await message.Content!.ReadAsStringAsync(token);
        using var json=JsonDocument.Parse(body);
        if(body.Contains("example-value") || json.RootElement.GetProperty("messages")[1].GetProperty("content").GetString()!="Hello")
            throw new Exception("Unexpected content");
        return new(HttpStatusCode.OK){Content=new StringContent("""{"choices":[{"message":{"content":"こんにちは"},"finish_reason":"stop"}]}""")};
    }
}
