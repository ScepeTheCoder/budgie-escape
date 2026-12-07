export default function makeToken() { 
   const bytes = new Uint8Array(18);
   crypto.getRandomValues(bytes);
   const string = Array.from(bytes, (byte) => (byte % 16).toString(16)).join(''); 
   return `${string.slice(0,9)}4-${string.slice(9,12)}5-${string.slice(12,18)}a7`;
}